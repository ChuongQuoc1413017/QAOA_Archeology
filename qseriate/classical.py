"""Classical seriation baselines and exact / heuristic minimum-path solvers."""
import numpy as np
from numba import njit
from scipy.cluster.hierarchy import leaves_list, linkage, optimal_leaf_ordering
from scipy.spatial.distance import squareform


def path_length(order, D) -> float:
    o = np.asarray(order)
    return float(D[o[:-1], o[1:]].sum())


# --------------------------------------------------------------------------- spectral / CA / OLO
def ca_order(C) -> np.ndarray:
    """Correspondence analysis: order rows by their first-axis score."""
    X = np.asarray(getattr(C, "values", C), dtype=float)
    P = X / X.sum()
    r, c = P.sum(1), P.sum(0)
    S = (P - np.outer(r, c)) / np.sqrt(np.outer(r, c))
    U, _, _ = np.linalg.svd(S, full_matrices=False)
    return np.argsort(U[:, 0] / np.sqrt(r), kind="stable")


def spectral_order(D) -> np.ndarray:
    """Fiedler-vector seriation of the similarity graph (Atkins et al. 1998)."""
    S = D.max() - D
    np.fill_diagonal(S, 0)
    L = np.diag(S.sum(1)) - S
    _, v = np.linalg.eigh(L)
    return np.argsort(v[:, 1], kind="stable")


def olo_order(D, method: str = "average") -> np.ndarray:
    """Hierarchical clustering + optimal leaf ordering (Bar-Joseph et al. 2001)."""
    y = squareform(D, checks=False)
    return leaves_list(optimal_leaf_ordering(linkage(y, method), y))


# --------------------------------------------------------------------------- exact: Held-Karp
@njit(cache=True)
def _held_karp(D):
    n = D.shape[0]
    full = 1 << n
    dp = np.full((full, n), np.inf)
    par = np.full((full, n), -1, np.int8)
    for i in range(n):
        dp[1 << i, i] = 0.0
    for mask in range(1, full):
        for j in range(n):
            if not (mask >> j) & 1:
                continue
            v = dp[mask, j]
            if v == np.inf:
                continue
            for k in range(n):
                if (mask >> k) & 1:
                    continue
                m2 = mask | (1 << k)
                w = v + D[j, k]
                if w < dp[m2, k]:
                    dp[m2, k] = w
                    par[m2, k] = j
    end = 0
    for j in range(n):
        if dp[full - 1, j] < dp[full - 1, end]:
            end = j
    best = dp[full - 1, end]
    order = np.empty(n, np.int64)
    mask = full - 1
    for pos in range(n - 1, -1, -1):
        order[pos] = end
        prev = par[mask, end]
        mask ^= 1 << end
        end = prev
    return order, best


def held_karp(D):
    """Exact minimum Hamiltonian path, O(2^n n^2). Returns (order, length)."""
    if len(D) > 21:
        raise ValueError("Held-Karp is limited to n <= 21 here")
    order, best = _held_karp(np.ascontiguousarray(D, dtype=np.float64))
    return order, float(best)


# --------------------------------------------------------------------------- heuristic: 2-opt + Or-opt
@njit(cache=True)
def _d(D, a, b):
    if a < 0 or b < 0:
        return 0.0
    return D[a, b]


@njit(cache=True)
def _local_search(D, order):
    n = order.shape[0]
    eps = 1e-12
    improved = True
    while improved:
        improved = False
        # 2-opt: reverse order[i..j]
        for i in range(n - 1):
            for j in range(i + 1, n):
                a = order[i - 1] if i > 0 else -1
                b = order[j + 1] if j < n - 1 else -1
                old = _d(D, a, order[i]) + _d(D, order[j], b)
                new = _d(D, a, order[j]) + _d(D, order[i], b)
                if new < old - eps:
                    order[i:j + 1] = order[i:j + 1][::-1].copy()
                    improved = True
        # Or-opt: move a segment of length 1-3 elsewhere, either orientation
        for L in range(1, 4):
            if L >= n:
                break
            i = 0
            while i + L <= n:
                p = order[i - 1] if i > 0 else -1
                q = order[i + L] if i + L < n else -1
                s0, s1 = order[i], order[i + L - 1]
                gain = _d(D, p, s0) + _d(D, s1, q) - _d(D, p, q)
                rest = np.concatenate((order[:i], order[i + L:]))
                m = rest.shape[0]
                best_delta, best_j, best_rev = -eps, -1, False
                for j in range(m + 1):
                    if j == i:
                        continue                                  # original slot
                    u = rest[j - 1] if j > 0 else -1
                    v = rest[j] if j < m else -1
                    base = _d(D, u, v)
                    fwd = _d(D, u, s0) + _d(D, s1, v) - base - gain
                    rev = _d(D, u, s1) + _d(D, s0, v) - base - gain
                    if fwd < best_delta:
                        best_delta, best_j, best_rev = fwd, j, False
                    if rev < best_delta:
                        best_delta, best_j, best_rev = rev, j, True
                if best_j >= 0:
                    seg = order[i:i + L].copy()
                    if best_rev:
                        seg = seg[::-1].copy()
                    order[:] = np.concatenate((rest[:best_j], seg, rest[best_j:]))
                    improved = True
                i += 1
    return order


def local_search(D, init) -> np.ndarray:
    return _local_search(np.ascontiguousarray(D, dtype=np.float64), np.array(init, dtype=np.int64).copy())


def multistart_local_search(D, restarts: int = 100, seed: int = 0, inits=()):
    """Best of 2-opt + Or-opt from the given starts plus `restarts` random starts."""
    rng = np.random.default_rng(seed)
    starts = [np.asarray(o) for o in inits] + [rng.permutation(len(D)) for _ in range(restarts)]
    best, best_len = None, np.inf
    for s in starts:
        o = local_search(D, s)
        L = path_length(o, D)
        if L < best_len - 1e-12:
            best, best_len = o, L
    return best, best_len
