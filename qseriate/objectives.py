"""A family of seriation objectives that are all quadratic in the one-hot permutation encoding.

    F(order) = sum_{i<j} d_ij * h(|pos_i - pos_j|)          (minimised)

| name      | h(k)              | meaning                                                         |
|-----------|-------------------|-----------------------------------------------------------------|
| "path"    | 1 if k == 1 else 0| minimum-path (Hamiltonian path) seriation: neighbours only       |
| "linear"  | -k                | dissimilar units far apart, linearly (Hubert's linear seriation)|
| "inertia" | -k^2              | dissimilar units far apart, quadratically; equivalent to 2-SUM  |
|           |                   | with similarity c - d, whose relaxation is spectral seriation   |

Each is a QUBO with couplings x_it x_ju of weight d_ij h(|t-u|), so every solver in this package
(annealing, X/XY-QAOA, subspace simulation, Q-LNS) accepts any of them.
"""
import numpy as np
from numba import njit

OBJECTIVES = ("path", "linear", "inertia")


def h_vector(name: str, n: int) -> np.ndarray:
    k = np.arange(n, dtype=float)
    if name == "path":
        return (k == 1).astype(float)
    if name == "linear":
        return -k
    if name == "inertia":
        return -(k ** 2)
    raise ValueError(name)


def objective(order, D, name="path") -> float:
    o = np.asarray(order)
    n = len(o)
    pos = np.empty(n, dtype=int)
    pos[o] = np.arange(n)
    H = h_vector(name, n)
    iu = np.triu_indices(n, 1)
    return float((np.asarray(D)[iu] * H[np.abs(pos[iu[0]] - pos[iu[1]])]).sum())


@njit(cache=True)
def _swap_ls(D, H, pos):
    n = len(pos)
    improved = True
    while improved:
        improved = False
        for a in range(n):
            for b in range(a + 1, n):
                pa, pb = pos[a], pos[b]
                d = 0.0
                for o in range(n):
                    if o == a or o == b:
                        continue
                    po = pos[o]
                    d += (D[a, o] - D[b, o]) * (H[abs(pb - po)] - H[abs(pa - po)])
                if d < -1e-12:
                    pos[a], pos[b] = pb, pa
                    improved = True
    return pos


def swap_local_search(D, H, init):
    n = len(D)
    pos = np.empty(n, np.int64)
    pos[np.asarray(init)] = np.arange(n)
    pos = _swap_ls(np.ascontiguousarray(D, float), np.ascontiguousarray(H, float), pos)
    return np.argsort(pos)


def solve_objective(D, name, restarts=100, seed=0, inits=()):
    """Best-known order for an objective: exact Held-Karp for path (n <= 20), else multi-start local
    search (2-opt/Or-opt for path, pairwise swaps for the global objectives)."""
    from .classical import held_karp, multistart_local_search
    if name == "path":
        if len(D) <= 20:
            return held_karp(D)[0]
        return multistart_local_search(D, restarts=restarts, seed=seed, inits=inits)[0]
    H = h_vector(name, len(D))
    rng = np.random.default_rng(seed)
    best, bv = None, np.inf
    for s in list(inits) + [rng.permutation(len(D)) for _ in range(restarts)]:
        o = swap_local_search(D, H, s)
        v = objective(o, D, name)
        if v < bv - 1e-9:
            best, bv = o, v
    return best


def perm_costs(perms, D, name):
    """Objective of every row of `perms` (orders), vectorised over pairs of positions."""
    n = perms.shape[1]
    H = h_vector(name, n)
    c = np.zeros(len(perms))
    for t in range(n):
        for u in range(t + 1, n):
            if H[u - t]:
                c += H[u - t] * D[perms[:, t], perms[:, u]]
    return c


@njit(cache=True)
def _perm_sa(D, H, pos, iters, T0, T1, seed):
    np.random.seed(seed)
    n = len(pos)
    cur = 0.0
    best_pos = pos.copy()
    best = 0.0
    for t in range(iters):
        T = T0 * (T1 / T0) ** (t / max(1, iters - 1))
        a = np.random.randint(n)
        b = np.random.randint(n - 1)
        if b >= a:
            b += 1
        pa, pb = pos[a], pos[b]
        d = 0.0
        for o in range(n):
            if o == a or o == b:
                continue
            po = pos[o]
            d += (D[a, o] - D[b, o]) * (H[abs(pb - po)] - H[abs(pa - po)])
        if d < 0 or np.random.random() < np.exp(-d / T):
            pos[a], pos[b] = pb, pa
            cur += d
            if cur < best - 1e-12:
                best = cur
                best_pos[:] = pos
    return best_pos


def perm_sa(D, name="inertia", sweeps=2000, restarts=8, seed=0, inits=None):
    """Simulated annealing directly on orderings (pairwise swaps, exact O(n) deltas), followed by a swap
    local search.  `sweeps` x n(n-1)/2 moves per restart; geometric cooling from T0 to T1, both set from the
    spread of single-swap deltas at the start ordering.  The strong classical counterpart of QUBO annealing."""
    D = np.asarray(D, float)
    n = len(D)
    H = h_vector(name, n)
    rng = np.random.default_rng(seed)
    starts = [np.asarray(o) for o in (inits or [])] + [rng.permutation(n) for _ in range(restarts)]
    best_o, best_v = None, np.inf
    for r, o in enumerate(starts):
        pos = np.empty(n, dtype=np.int64)
        pos[o] = np.arange(n)
        sample = []
        for _ in range(200):                                       # delta scale at the start ordering
            a, b = rng.choice(n, 2, replace=False)
            q = pos.copy(); q[a], q[b] = q[b], q[a]
            sample.append(abs(objective(np.argsort(q), D, name) - objective(o, D, name)))
        scale = float(np.median(sample)) or 1.0
        pos = _perm_sa(D, H, pos, int(sweeps * n * (n - 1) // 2), 0.5 * scale, 1e-4 * scale, int(seed * 1000 + r))
        pos = _swap_ls(D, H, pos)
        order = np.argsort(pos)
        v = objective(order, D, name)
        if v < best_v:
            best_o, best_v = order, v
    return best_o
