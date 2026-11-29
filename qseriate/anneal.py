"""Single-flip simulated annealing on a QUBO (a classical stand-in for a quantum annealer).

The same upper-triangular matrix U can be sent to D-Wave with
``dimod.BinaryQuadraticModel.from_qubo({(a, b): U[a, b] ...}, offset=const)``.
"""
import numpy as np
from numba import njit, prange

from .qubo import decode


@njit(parallel=True, cache=True)
def _sa(W, h, reads, sweeps, T0, T1, seed):
    N = h.shape[0]
    X = np.zeros((reads, N), np.int8)
    for r in prange(reads):
        np.random.seed(seed + r)
        x = np.zeros(N, np.float64)
        for k in range(N):
            x[k] = 1.0 if np.random.random() < 0.5 else 0.0
        field = W @ x
        for s in range(sweeps):
            T = T0 * (T1 / T0) ** (s / max(sweeps - 1, 1))
            for k in range(N):
                dE = (1 - 2 * x[k]) * (h[k] + field[k])
                if dE <= 0 or np.random.random() < np.exp(-dE / T):
                    d = 1 - 2 * x[k]
                    x[k] += d
                    for b in range(N):
                        field[b] += d * W[b, k]
        for k in range(N):
            X[r, k] = np.int8(x[k])
    return X


def simulated_annealing(U, const, reads=200, sweeps=2000, T0=None, T1=None, seed=0):
    W = U + U.T
    np.fill_diagonal(W, 0)
    h = np.diag(U).copy()
    T0 = float(T0 or np.abs(W).max())
    T1 = float(T1 or 0.01 * np.abs(h[h != 0]).min())
    X = _sa(np.ascontiguousarray(W), np.ascontiguousarray(h), reads, sweeps, T0, T1, seed)
    Xf = X.astype(float)
    E = (Xf @ h) + 0.5 * np.einsum("ri,ij,rj->r", Xf, W, Xf) + const
    return X, E


def sa_seriation(D, A_factor=None, reads=200, sweeps=2000, seed=0, objective="path", A=None):
    """Solve the seriation QUBO by SA. Returns best valid order (or None) and read statistics.

    The penalty is A = A_factor * (largest coupling of one variable's cost row): for the path objective
    that is max d, for the dense global objectives it scales with the coupling range."""
    from .qubo import seriation_qubo
    n = len(D)
    U0, _, _ = seriation_qubo(D, A=0.0, objective=objective)
    W0 = np.abs(U0 + U0.T)
    w = W0.max()
    if A is not None:                           # explicit penalty (E12 sensitivity sweep)
        A = float(A)
    elif objective == "path":                   # penalty scale = largest coupling (tuned in E1 sweep)
        A = (0.8 if A_factor is None else A_factor) * w
    else:                                       # dense objectives: mean coupling mass per variable
        A = (0.5 if A_factor is None else A_factor) * W0.sum(1).max() / max(n - 1, 1)
    U, const, A = seriation_qubo(D, A=A, objective=objective)
    X, E = simulated_annealing(U, const, reads=reads, sweeps=sweeps, T0=0.3 * A,
                               T1=(0.005 if objective == "path" else 0.002) * w, seed=seed)
    dec = [decode(x, n) for x in X]
    valid = np.array([ok for _, ok in dec])
    if not valid.any():
        return None, dict(valid_reads=0.0, best_energy=np.nan, energies=E, valid=valid)
    idx = np.where(valid)[0][np.argmin(E[valid])]
    return dec[idx][0], dict(valid_reads=valid.mean(), best_energy=float(E[idx]), energies=E, valid=valid)
