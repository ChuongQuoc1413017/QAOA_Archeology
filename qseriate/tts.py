"""Classical heuristics on orderings with an exact count of cost queries, for time-to-solution (TTS) studies.

One *query* = evaluating the criterion change of one candidate ordering (a pairwise swap, exact O(n) delta).
This is the classical counterpart of one QAOA shot.  For each heuristic, a run with budget B either reaches the
known optimum or not; with success probability s(B) over independent runs,
    TTS99(B) = B * ceil(ln 0.01 / ln(1 - s(B)))   and   TTS99 = min_B TTS99(B).
"""
from __future__ import annotations

import math

import numpy as np
from numba import njit

from .objectives import h_vector, objective


@njit(cache=True)
def _delta(D, H, pos, a, b):
    n = len(pos)
    pa, pb = pos[a], pos[b]
    d = 0.0
    for o in range(n):
        if o != a and o != b:
            po = pos[o]
            d += (D[a, o] - D[b, o]) * (H[abs(pb - po)] - H[abs(pa - po)])
    return d


@njit(cache=True)
def _sa(D, H, pos, cur, target, budget, T0, T1, seed):
    np.random.seed(seed)
    n = len(pos)
    best = cur
    for t in range(budget):
        T = T0 * (T1 / T0) ** (t / max(1, budget - 1))
        a = np.random.randint(n)
        b = np.random.randint(n - 1)
        if b >= a:
            b += 1
        d = _delta(D, H, pos, a, b)
        if d < 0 or np.random.random() < math.exp(-d / T):
            pos[a], pos[b] = pos[b], pos[a]
            cur += d
            if cur < best:
                best = cur
                if best <= target:
                    return True
    return best <= target


@njit(cache=True)
def _tabu(D, H, pos, cur, target, budget, tenure, seed):
    np.random.seed(seed)
    n = len(pos)
    tabu = np.zeros((n, n), dtype=np.int64)
    used, it, best = 0, 0, cur
    while used + n * (n - 1) // 2 <= budget:
        it += 1
        bd, ba, bb = 1e300, -1, -1
        for a in range(n):
            for b in range(a + 1, n):
                d = _delta(D, H, pos, a, b)
                used += 1
                if (tabu[a, b] < it or cur + d < best) and d < bd:   # aspiration: allow if it beats the best
                    bd, ba, bb = d, a, b
        if ba < 0:
            break
        pos[ba], pos[bb] = pos[bb], pos[ba]
        cur += bd
        tabu[ba, bb] = it + tenure + np.random.randint(3)
        if cur < best:
            best = cur
            if best <= target:
                return True
    return best <= target


@njit(cache=True)
def _pt(D, H, P, curs, temps, target, budget, seed):
    np.random.seed(seed)
    R, n = P.shape
    used = 0
    while used + R <= budget:
        for r in range(R):
            a = np.random.randint(n)
            b = np.random.randint(n - 1)
            if b >= a:
                b += 1
            d = _delta(D, H, P[r], a, b)
            used += 1
            if d < 0 or np.random.random() < math.exp(-d / temps[r]):
                P[r, a], P[r, b] = P[r, b], P[r, a]
                curs[r] += d
                if curs[r] <= target:
                    return True
        r = np.random.randint(R - 1)                                  # replica exchange between neighbours
        x = (1 / temps[r] - 1 / temps[r + 1]) * (curs[r] - curs[r + 1])
        if x >= 0 or np.random.random() < math.exp(x):
            tmp = P[r].copy(); P[r] = P[r + 1]; P[r + 1] = tmp
            c = curs[r]; curs[r] = curs[r + 1]; curs[r + 1] = c
    return False


def _scale(D, H, rng, n):
    pos = rng.permutation(n).astype(np.int64)
    return float(np.median([abs(_delta(D, H, pos, *rng.choice(n, 2, replace=False))) for _ in range(100)])) or 1.0


def success(D, name, solver, budget, runs, optimum, seed=0):
    """Share of `runs` independent runs that reach `optimum` within `budget` queries."""
    D = np.asarray(D, float)
    n = len(D)
    H = h_vector(name, n)
    rng = np.random.default_rng(seed)
    sc = _scale(D, H, rng, n)
    tol = 1e-9 * max(1.0, abs(optimum))
    hits = 0
    for r in range(runs):
        o = rng.permutation(n)
        pos = np.empty(n, dtype=np.int64)
        pos[o] = np.arange(n)
        cur = objective(o, D, name)
        if cur <= optimum + tol:
            hits += 1
            continue
        s = int(rng.integers(1 << 30))
        if solver == "sa":
            ok = _sa(D, H, pos, cur, optimum + tol, budget, 0.5 * sc, 1e-3 * sc, s)
        elif solver == "tabu":
            ok = _tabu(D, H, pos, cur, optimum + tol, budget, max(2, n // 2), s)
        elif solver == "pt":
            R = 4
            P = np.empty((R, n), dtype=np.int64)
            curs = np.empty(R)
            for k in range(R):
                oo = rng.permutation(n)
                P[k][oo] = np.arange(n)
                curs[k] = objective(oo, D, name)
            ok = _pt(D, H, P, curs, sc * np.geomspace(0.01, 1.0, R), optimum + tol, budget, s)
        elif solver == "random":
            ok = False
            for _ in range(budget):
                if objective(rng.permutation(n), D, name) <= optimum + tol:
                    ok = True
                    break
        else:
            raise ValueError(solver)
        hits += bool(ok)
    return hits / runs


def tts99(budget, s):
    if s <= 0:
        return float("inf")
    if s >= 1:
        return float(budget)
    return float(budget * math.ceil(math.log(0.01) / math.log1p(-s)))
