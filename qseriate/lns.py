"""Hybrid quantum large-neighbourhood search (Q-LNS) for seriations too large for one circuit.

A window of k consecutive positions is re-ordered with every other assemblage held fixed.  Each window is a
k!-state sub-problem (k^2 qubits) solved by one of:

* ``"qaoa"``        - XY-QAOA trained on this window (exact subspace simulation), then best of `shots` samples
* ``"qaoa_fixed"``  - XY-QAOA with angles trained ONCE elsewhere and reused unchanged (parameter transfer);
                      a window then costs only its `shots` samples
* ``"random"``      - best of `shots` uniformly random orderings
* ``"local"``       - classical stochastic local search: `shots` cost evaluations of random pairwise swaps,
                      each kept if it improves (first improvement)
* ``"sa"``          - classical simulated annealing over pairwise swaps, `shots` cost evaluations; the
                      temperature adapts to the cost differences seen so far and cools linearly to zero
* ``"steepest"``    - classical best-improvement descent: scan all k(k-1)/2 swaps, move to the best, repeat
                      until `shots` evaluations are spent or no swap improves
* ``"grover_fixed"``- Grover-mixer QAOA with transferred angles (qseriate.grover), `shots` samples
* ``"exact"``       - enumeration of all k! orderings (upper bound on what any window solver can do)

Cost accounting (``stats["budget_total"]``) is in *cost-function queries*: one shot of a quantum sampler, one
evaluation of a classical heuristic, or one shot spent estimating an expectation value during training.
Training uses ``shots_per_expectation`` shots per expectation value (default 100, a lower bound; precise
estimates on hardware need ~10^3) and `expectations_per_step` per optimiser step (also a lower bound).

Improvements are accepted; sweeps repeat until a full sweep changes nothing.
"""
from __future__ import annotations

import time

import numpy as np

from .objectives import objective as obj_value
from . import grover
from .subspace import fixed_angle_probs, perm_space, train_xy

SHOTS_PER_EXPECTATION = 100


def _local(space, c, budget, rng):
    cur, P = 0, len(space.partner)                              # 0 = identity = current window
    for _ in range(budget):
        nb = int(space.partner[rng.integers(P)][cur])
        if c[nb] < c[cur]:
            cur = nb
    return cur


def _sa(space, c, budget, rng):
    cur = best = 0
    P, seen = len(space.partner), []
    for t in range(budget):
        nb = int(space.partner[rng.integers(P)][cur])
        d = c[nb] - c[cur]
        seen.append(abs(d))
        T = (np.mean(seen) + 1e-12) * (1 - t / budget)          # adaptive scale, linear cooling to 0
        if d < 0 or rng.random() < np.exp(-d / T):
            cur = nb
            if c[cur] < c[best]:
                best = cur
    return best


def _steepest(space, c, budget):
    cur, used = 0, 0
    while used + len(space.partner) <= budget:
        nbs = np.array([idx[cur] for idx in space.partner])
        used += len(nbs)
        j = int(nbs[np.argmin(c[nbs])])
        if c[j] >= c[cur]:
            break
        cur = j
    return cur


def _solve_window(space, c, solver, shots, p, rng, stats, params, spe):
    opt = np.isclose(c, c.min())
    if solver == "exact":
        return int(np.argmin(c))
    if solver == "random":
        idx = rng.integers(0, space.N, size=shots)
        return int(idx[np.argmin(c[idx])])
    if solver == "local":
        return _local(space, c, shots, rng)
    if solver == "sa":
        return _sa(space, c, shots, rng)
    if solver == "steepest":
        return _steepest(space, c, shots)
    if solver == "grover_fixed":
        probs = grover.fixed_angle_probs(space, c, params)
        stats["p_opt"].append(float(probs[opt].sum()))
        samp = rng.choice(space.N, size=shots, p=probs / probs.sum())
        return int(samp[np.argmin(c[samp])])
    if solver in ("qaoa", "qaoa_fixed"):
        if solver == "qaoa":
            res = train_xy(space, c, p_max=p, maxiter=40, grid=8)[-1]
            probs = res["probs"]
            stats["train_evals"] += res["evals"]
            stats["budget_total"] += res["evals"] * spe
        else:
            probs = fixed_angle_probs(space, c, params)
        stats["p_opt"].append(float(probs[opt].sum()))
        samp = rng.choice(space.N, size=shots, p=probs / probs.sum())
        return int(samp[np.argmin(c[samp])])
    raise ValueError(solver)


def qlns(D, init_order, k=6, solver="qaoa", shots=32, p=2, max_sweeps=20, seed=0, objective="path",
         params=None, shots_per_expectation=SHOTS_PER_EXPECTATION):
    """Returns (order, stats).  For ``solver="qaoa_fixed"`` pass the transferred angles as `params`."""
    if solver in ("qaoa_fixed", "grover_fixed") and params is None:
        raise ValueError("qaoa_fixed needs params (e.g. from subspace.train_shared_angles)")
    D = np.asarray(D, float)
    n = len(D)
    order = np.array(init_order, dtype=int).copy()
    k = min(k, n)
    space = perm_space(k)
    rng = np.random.default_rng(seed)
    stats = dict(p_opt=[], windows=0, accepted=0, train_evals=0, budget_total=0)
    hist = [obj_value(order, D, objective)]
    t0 = time.time()
    for _ in range(max_sweeps):
        changed = False
        for s in range(0, n - k + 1):
            items = order[s:s + k].copy()
            c = space.window_costs(D, order, s, objective)
            cur = c[0]                                               # identity = current window
            j = _solve_window(space, c, solver, shots, p, rng, stats, params, shots_per_expectation)
            stats["windows"] += 1
            if c[j] < cur - 1e-9:
                order[s:s + k] = items[space.perms[j]]
                stats["accepted"] += 1
                changed = True
        hist.append(obj_value(order, D, objective))
        if not changed:
            break
    stats["seconds"] = time.time() - t0
    per_window = 0 if solver == "exact" else shots
    stats["shots_total"] = stats["windows"] * per_window                 # sampling shots / heuristic queries only
    stats["budget_total"] += stats["shots_total"] if solver != "exact" else stats["windows"] * space.N
    stats["mean_window_P_opt"] = float(np.mean(stats["p_opt"])) if stats["p_opt"] else np.nan
    return order, dict(stats, history=hist, qubits_per_window=k * k)
