"""Exact simulation of permutation-swap (XY) QAOA inside the n!-dimensional valid subspace.

The gate-level circuit (``qseriate.gate``) acts on n^2 qubits.  Its swap mixer is a product of
4-qubit gates  G(i,j,t,t') = exp(-i beta (|1100><0011| + h.c.))  on wires (x_it, x_jt', x_it', x_jt),
applied with the position pair (t,t') in the OUTER loop.  Restricted to valid one-hot states:

* every G maps a valid ordering to a valid ordering, so the state never leaves the n!-dim subspace;
* for fixed (t,t') the gates with different item pairs act on disjoint 2-dim blocks, so their product
  is exactly  exp(-i beta P_tt') = cos(beta) I - i sin(beta) P_tt',  P_tt' = swap of positions t and t'.

A depth-p layer is therefore  prod_{t<t'} exp(-i beta P_tt') . exp(-i gamma C)  with C = path length,
which costs n! amplitudes instead of 2^(n^2).  ``tests/test_subspace.py`` checks this against the
PennyLane circuit to machine precision at n = 4.
"""
from __future__ import annotations

import itertools
import math
from functools import lru_cache

import numpy as np
from numba import njit, prange
from scipy.optimize import minimize


class PermSpace:
    """Valid orderings of n items in lexicographic order, with partner maps for position swaps."""

    def __init__(self, n: int):
        if n > 10:
            raise ValueError("n <= 10 (n! amplitudes)")
        self.n = n
        self.perms = np.array(list(itertools.permutations(range(n))), dtype=np.int8)  # row = order
        self.N = len(self.perms)
        base = n ** np.arange(n - 1, -1, -1, dtype=np.int64)
        keys = self.perms.astype(np.int64) @ base                 # base-n key; sorted = lexicographic
        self.pairs = list(itertools.combinations(range(n), 2))
        self.partner = []
        for t, u in self.pairs:
            a, b = self.perms[:, t].astype(np.int64), self.perms[:, u].astype(np.int64)
            swapped = keys + (b - a) * base[t] + (a - b) * base[u]
            self.partner.append(np.searchsorted(keys, swapped).astype(np.int32))

    def costs(self, D, objective: str = "path") -> np.ndarray:
        from .objectives import perm_costs
        return perm_costs(self.perms, np.asarray(D, float), objective)

    def window_costs(self, D, order, s: int, objective: str = "path") -> np.ndarray:
        """Objective (up to a constant) of every re-ordering of positions s..s+k-1 of `order`,
        all other units fixed.  Row 0 (identity) is the current window."""
        from .objectives import h_vector, perm_costs
        D = np.asarray(D, float)
        order = np.asarray(order)
        n, k = len(order), self.n
        items = order[s:s + k]
        P = items[self.perms]
        c = perm_costs(P, D, objective) if k > 1 else np.zeros(len(P))
        H = h_vector(objective, n)
        out_pos = np.r_[np.arange(s), np.arange(s + k, n)]
        if len(out_pos):
            outs = order[out_pos]
            # M[a, slot] = sum_o D[items[a], o] * h(|s + slot - pos_o|)
            M = D[np.ix_(items, outs)] @ H[np.abs((s + np.arange(k))[None, :] - out_pos[:, None])]
            for slot in range(k):
                c = c + M[self.perms[:, slot], slot]
        return c


@lru_cache(maxsize=4)
def perm_space(n: int) -> PermSpace:
    return PermSpace(n)


# --------------------------------------------------------------------------- evolution + gradient
@njit(parallel=True, cache=True)
def _mix(psi, idx, cb, sb):
    """In place: psi <- (cb I - i sb P) psi for an involution P without fixed points (sb < 0 undoes)."""
    for k in prange(idx.shape[0]):
        j = idx[k]
        if k < j:
            a, b = psi[k], psi[j]
            psi[k] = cb * a - 1j * sb * b
            psi[j] = cb * b - 1j * sb * a


@njit(parallel=True, cache=True)
def _overlap_P(lam, psi, idx):
    """<lam| P |psi>."""
    acc = 0.0 + 0.0j
    for k in prange(idx.shape[0]):
        acc += np.conj(lam[k]) * psi[idx[k]]
    return acc


def adjacent_partners(space: PermSpace) -> list:
    """Swap maps of neighbouring positions only (t, t+1): the 'local' swap mixer.  Adjacent transpositions
    generate the symmetric group, so this mixer still connects all n! orderings (tests check it)."""
    return [idx for (t, u), idx in zip(space.pairs, space.partner) if u == t + 1]


def _start(space, psi0):
    if psi0 is None:
        return np.full(space.N, 1 / math.sqrt(space.N), dtype=np.complex128)
    return np.array(psi0, dtype=np.complex128)


def basis_state(space: PermSpace, order) -> np.ndarray:
    """|order> as a start vector (what hardware can prepare with X gates only)."""
    psi = np.zeros(space.N, dtype=np.complex128)
    psi[int(np.flatnonzero((space.perms == np.asarray(order)).all(1))[0])] = 1.0
    return psi


def evolve(space: PermSpace, c: np.ndarray, gammas, betas, partners=None, psi0=None) -> np.ndarray:
    parts = space.partner if partners is None else partners
    psi = _start(space, psi0)
    for g, b in zip(gammas, betas):
        psi *= np.exp(-1j * g * c)
        cb, sb = math.cos(b), math.sin(b)
        for idx in parts:
            _mix(psi, idx, cb, sb)
    return psi


def energy_and_grad(space: PermSpace, c: np.ndarray, params: np.ndarray, partners=None, psi0=None):
    """<C> and its exact gradient w.r.t. (gammas, betas) by the adjoint method."""
    p = len(params) // 2
    gammas, betas = params[:p], params[p:]
    parts = space.partner if partners is None else partners
    psi = evolve(space, c, gammas, betas, parts, psi0)
    E = float(np.real(np.vdot(psi, c * psi)))
    lam = c * psi
    gg, gb = np.zeros(p), np.zeros(p)
    for layer in range(p - 1, -1, -1):
        cb, sb = math.cos(betas[layer]), math.sin(betas[layer])
        for idx in reversed(parts):
            gb[layer] += 2 * _overlap_P(lam, psi, idx).imag
            _mix(psi, idx, cb, -sb)
            _mix(lam, idx, cb, -sb)
        gg[layer] += 2 * np.imag(np.vdot(lam, c * psi))
        ph = np.exp(1j * gammas[layer] * c)
        psi *= ph
        lam *= ph
    return E, np.concatenate([gg, gb])


def energy(space: PermSpace, c: np.ndarray, params, partners=None, psi0=None) -> float:
    p = len(params) // 2
    psi = evolve(space, c, params[:p], params[p:], partners, psi0)
    return float(np.real(np.vdot(psi, c * psi)))


def interp(params: np.ndarray) -> np.ndarray:
    """INTERP warm start (Zhou et al. 2020): depth-p optimum -> depth-(p+1) initial point."""
    p = len(params) // 2
    out = []
    for vec in (params[:p], params[p:]):
        v = np.concatenate([[0.0], vec, [0.0]])
        out.append([(i / p) * v[i] + ((p - i) / p) * v[i + 1] for i in range(p + 1)])
    return np.concatenate(out)


def train_xy(space: PermSpace, cost: np.ndarray, p_max: int = 3, maxiter: int = 200,
             grid: int = 16, normalise: bool = True, partners=None, psi0=None, x0=None):
    """Grid search at p = 1, INTERP to deeper p, L-BFGS-B with exact gradients.

    The cost is shifted to min 0 and scaled to max 1 so that the same angle ranges fit every problem.
    Returns a list of dicts (one per depth) with the trained angles and the output distribution.
    """
    c = np.asarray(cost, float)
    cn = (c - c.min()) / (np.ptp(c) or 1.0) if normalise else c
    gam = np.linspace(0.1, 3 * math.pi, grid)
    bet = np.linspace(0.05, math.pi / 2, grid)
    if x0 is None:
        best = min(((energy(space, cn, np.array([g, b]), partners, psi0), g, b) for g in gam for b in bet))
        x0 = np.array([best[1], best[2]])
        evals = grid * grid                                 # expectation-value estimates used so far
    else:
        x0, evals = np.asarray(x0, float), 0                # given p = 1 start (multi-start studies)
    out = []
    for p in range(1, p_max + 1):
        if p > 1:
            x0 = interp(x0)
        res = minimize(lambda x: energy_and_grad(space, cn, x, partners, psi0), x0, jac=True, method="L-BFGS-B",
                       options=dict(maxiter=maxiter))
        x0 = res.x
        evals += int(res.nfev) * expectations_per_step(p)
        psi = evolve(space, cn, x0[:p], x0[p:], partners, psi0)
        out.append(dict(p=p, params=x0.copy(), probs=np.abs(psi) ** 2, energy=float(res.fun),
                        nit=int(res.nit), nfev=int(res.nfev), evals=evals))
    return out


def expectations_per_step(p: int) -> int:
    """Expectation values a hardware run needs per optimiser step at depth p: one for <C> and a two-term
    parameter shift for each of the 2p angles.  This is a LOWER bound: an angle shared by many gates needs a
    shift per gate, so real training costs more."""
    return 1 + 4 * p


def train_shared_angles(space: PermSpace, costs: list, p: int = 2, grid: int = 8, maxiter: int = 200):
    """One set of angles for many problems (parameter transfer): minimise the mean normalised energy over
    `costs`.  Returns (params, evals) where evals counts expectation-value estimates summed over problems."""
    cns = [(c - c.min()) / (np.ptp(c) or 1.0) for c in map(lambda v: np.asarray(v, float), costs)]
    m = len(cns)

    def f(x):
        E, G = 0.0, 0.0
        for cn in cns:
            e, g = energy_and_grad(space, cn, x)
            E, G = E + e / m, G + g / m
        return E, G

    gam = np.linspace(0.1, 3 * math.pi, grid)
    bet = np.linspace(0.05, math.pi / 2, grid)
    best = min(((np.mean([energy(space, cn, np.array([g, b])) for cn in cns]), g, b) for g in gam for b in bet))
    x0 = np.array([best[1], best[2]])
    evals = grid * grid * m
    for q in range(1, p + 1):
        if q > 1:
            x0 = interp(x0)
        res = minimize(f, x0, jac=True, method="L-BFGS-B", options=dict(maxiter=maxiter))
        x0 = res.x
        evals += int(res.nfev) * expectations_per_step(q) * m
    return x0, evals


def fixed_angle_probs(space: PermSpace, cost: np.ndarray, params: np.ndarray) -> np.ndarray:
    """Output distribution of XY-QAOA with given (transferred) angles on a normalised cost: no training."""
    c = np.asarray(cost, float)
    cn = (c - c.min()) / (np.ptp(c) or 1.0)
    p = len(params) // 2
    return np.abs(evolve(space, cn, params[:p], params[p:])) ** 2


def evaluate(space: PermSpace, cost: np.ndarray, probs: np.ndarray, tol: float = 1e-9) -> dict:
    c = np.asarray(cost, float)
    opt = np.isclose(c, c.min(), rtol=0, atol=tol * max(1.0, abs(c.min())))
    p_opt = float(probs[opt].sum())
    base = opt.mean()
    return dict(P_optimal=p_opt, random_valid=float(base), enrichment=p_opt / base,
                approx_ratio=float(probs @ c / c.min()) if c.min() > 0 else np.nan,
                expected_gap_pct=float(100 * (probs @ c - c.min()) / c.min()) if c.min() > 0 else np.nan,
                top_order=space.perms[int(np.argmax(probs))].astype(int),
                shots_for_99pct=(float(np.ceil(np.log(0.01) / np.log1p(-p_opt))) if 1e-15 < p_opt < 1
                                 else (1.0 if p_opt >= 1 else float("inf"))))


def sample_orders(space: PermSpace, probs: np.ndarray, shots: int, rng) -> np.ndarray:
    idx = rng.choice(space.N, size=shots, p=probs / probs.sum())
    return space.perms[idx].astype(int)
