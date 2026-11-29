"""QUBO formulation of minimum-path seriation (one-hot permutation encoding, n^2 variables).

x[i*n + t] = 1  <=>  assemblage i is at position t.
H(x) = A sum_i (1 - sum_t x_it)^2 + A sum_t (1 - sum_i x_it)^2 + sum_t sum_{i!=j} d_ij x_it x_j,t+1
stored as an upper-triangular matrix U with H(x) = x^T U x + const.
"""
import itertools

import numpy as np


def seriation_qubo(D, A=None, objective="path"):
    """Penalty QUBO for any objective in qseriate.objectives (A = 0 gives the cost term only)."""
    from .objectives import h_vector
    D = np.asarray(D, dtype=float)
    n = len(D)
    N = n * n
    A = 2.2 * D.max() if A is None else float(A)
    U = np.zeros((N, N))
    v = lambda i, t: i * n + t  # noqa: E731

    def add(a, b, w):
        a, b = min(a, b), max(a, b)
        U[a, b] += w

    if A:
        for i in range(n):
            for t in range(n):
                add(v(i, t), v(i, t), -2 * A)              # -A from the row term, -A from the column term
            for t, t2 in itertools.combinations(range(n), 2):
                add(v(i, t), v(i, t2), 2 * A)
        for t in range(n):
            for i, i2 in itertools.combinations(range(n), 2):
                add(v(i, t), v(i2, t), 2 * A)
    H = h_vector(objective, n)
    shift = min(0.0, H[1:].min()) if n > 1 else 0.0
    H = H - shift                     # all couplings >= 0: identical on valid orderings, but extra 1-bits
    #                                   are no longer rewarded, so a moderate penalty A suffices
    for t in range(n):
        for u in range(t + 1, n):
            if not H[u - t]:
                continue
            for i in range(n):
                for j in range(n):
                    if i != j:
                        add(v(i, t), v(j, u), D[i, j] * H[u - t])
    const = 2 * n * A + shift * D[np.triu_indices(n, 1)].sum()
    return U, const, A


def qubo_energy(X, U, const):
    X = np.atleast_2d(X).astype(float)
    return np.einsum("ri,ij,rj->r", X, U, X) + const


def encode(order, n):
    x = np.zeros(n * n, dtype=np.int8)
    for t, i in enumerate(order):
        x[i * n + t] = 1
    return x


def decode(x, n):
    M = np.asarray(x).reshape(n, n)                     # rows = assemblages, cols = positions
    ok = bool((M.sum(0) == 1).all() and (M.sum(1) == 1).all())
    return (np.argmax(M, axis=0) if ok else None), ok
