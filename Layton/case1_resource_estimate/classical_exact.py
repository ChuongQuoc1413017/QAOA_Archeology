"""Exact classical solvers for the three seriation objectives, used as the baselines for the fault-tolerant
resource estimate.

Objectives (from ../../qseriate/objectives.py, minimised):
    F(order) = sum_{i<j} d_ij * h(|pos_i - pos_j|),  h = 1[k==1] (path), -k (linear), -k^2 (inertia)

* path    -> Held-Karp dynamic programme over subsets, O(2^n n^2)       (qseriate.classical.held_karp)
* linear  -> subset DP via the cut decomposition below, O(2^n n)          (new here, checked by brute force)
* inertia -> no subset DP known to us (2-SUM is NP-hard; George & Pothen 1997); exact baseline is
             exhaustive enumeration over n!/2 orderings with O(n) incremental updates (Heap's algorithm)

Cut decomposition for "linear":  sum_{i<j} d_ij |p_i - p_j| = sum_{k=1}^{n-1} w(S_k), where S_k is the set of
the first k units and w(S) = sum_{i in S, j not in S} d_ij.  Maximising it over orders is a shortest-path problem
on the subset lattice:  g(S) = w(S) + max_{v in S} g(S \\ {v}),  g(empty) = 0.
"""
import itertools
import os
import sys

import numpy as np
from numba import njit

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from qseriate.classical import held_karp            # noqa: E402  (read-only reuse of Case 1 code)
from qseriate.objectives import objective           # noqa: E402


# ------------------------------------------------------------------ linear: subset DP
@njit(cache=True)
def _linear_dp(D):
    n = D.shape[0]
    full = 1 << n
    rows = D.sum(axis=1)
    w = np.zeros(full)
    for S in range(1, full):
        v = 0
        while not (S >> v) & 1:
            v += 1
        R = S ^ (1 << v)
        inner = 0.0
        for u in range(n):
            if (R >> u) & 1:
                inner += D[v, u]
        w[S] = w[R] + rows[v] - 2.0 * inner
    g = np.full(full, -np.inf)
    arg = np.full(full, -1, np.int64)
    g[0] = 0.0
    for S in range(1, full):
        best, bv = -np.inf, -1
        for v in range(n):
            if (S >> v) & 1:
                val = g[S ^ (1 << v)]
                if val > best:
                    best, bv = val, v
        g[S] = best + (w[S] if S != full - 1 else 0.0)
        arg[S] = bv
    order = np.empty(n, np.int64)
    S = full - 1
    for k in range(n - 1, -1, -1):
        v = arg[S]
        order[k] = v
        S ^= 1 << v
    return order, -g[full - 1]


def linear_dp(D):
    """Exact optimum of the 'linear' objective. Returns (order, value)."""
    return _linear_dp(np.ascontiguousarray(D, np.float64))


# ------------------------------------------------------------------ inertia: exhaustive enumeration
@njit(cache=True)
def _inertia_brute(D):
    n = D.shape[0]
    perm = np.arange(n)                       # perm[t] = unit at position t
    pos = np.arange(n)                        # pos[u]  = position of unit u
    cur = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            cur -= D[i, j] * (pos[i] - pos[j]) ** 2
    best = cur
    best_perm = perm.copy()
    c = np.zeros(n, np.int64)
    i = 1
    count = 1
    while i < n:                              # Heap's algorithm: one transposition per new permutation
        if c[i] < i:
            a = 0 if i % 2 == 0 else c[i]
            ua, ub = perm[a], perm[i]
            pa, pb = pos[ua], pos[ub]
            d = 0.0
            for o in range(n):
                if o == ua or o == ub:
                    continue
                po = pos[o]
                d -= (D[ua, o] - D[ub, o]) * ((pb - po) ** 2 - (pa - po) ** 2)
            cur += d
            perm[a], perm[i] = ub, ua
            pos[ua], pos[ub] = pb, pa
            count += 1
            if cur < best - 1e-12:
                best = cur
                best_perm[:] = perm
            c[i] += 1
            i = 1
        else:
            c[i] = 0
            i += 1
    return best_perm, best, count


def inertia_brute(D):
    """Exact optimum of the 'inertia' objective by enumerating all n! orders. Returns (order, value, count)."""
    return _inertia_brute(np.ascontiguousarray(D, np.float64))


# ------------------------------------------------------------------ self-check against plain brute force
def _check(n_max=8, trials=5, seed=0):
    rng = np.random.default_rng(seed)
    for n in range(3, n_max + 1):
        for _ in range(trials):
            X = rng.random((n, 4))
            D = np.abs(X[:, None, :] - X[None, :, :]).sum(-1)
            truth = {name: min(objective(p, D, name) for p in itertools.permutations(range(n)))
                     for name in ("path", "linear", "inertia")}
            assert abs(held_karp(D)[1] - truth["path"]) < 1e-9
            o, v = linear_dp(D)
            assert abs(v - truth["linear"]) < 1e-9 and abs(objective(o, D, "linear") - v) < 1e-9
            o, v, cnt = inertia_brute(D)
            assert cnt == np.prod(range(1, n + 1))
            assert abs(v - truth["inertia"]) < 1e-9 and abs(objective(o, D, "inertia") - v) < 1e-9
    print(f"exact solvers agree with brute force for n = 3..{n_max}")


if __name__ == "__main__":
    _check()
