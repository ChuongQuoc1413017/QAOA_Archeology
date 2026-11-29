"""Penalty-QUBO QAOA with the standard transverse-field (X) mixer, simulated on the full 2^(n^2) statevector
with numpy (fast enough for n = 4, 16 qubits).  Same circuit as qseriate.gate.make_qaoa(mixer="x"), without the
gate-level overhead, so that the X-vs-XY comparison can be repeated over many sub-problems and seeds.
"""
from __future__ import annotations

import math

import numpy as np
from scipy.optimize import minimize

from .gate import all_bitstrings
from .qubo import decode, qubo_energy, seriation_qubo


class XProblem:
    def __init__(self, D, objective="path", A=None):
        D = np.asarray(D, float)
        self.n = n = len(D)
        self.N = n * n
        U, const, self.A = seriation_qubo(D, A=A, objective=objective)
        X = all_bitstrings(self.N)                                  # wire 0 = most significant bit
        self.E = qubo_energy(X, U, const)
        self.valid = np.array([decode(x, n)[1] for x in X])
        e = self.E
        self.En = (e - e.min()) / (np.ptp(e) or 1.0)                # normalised cost layer
        opt_val = e[self.valid].min()
        self.optimal = self.valid & np.isclose(e, opt_val)


def evolve(prob: XProblem, gammas, betas):
    N = prob.N
    psi = np.full(2 ** N, 1 / math.sqrt(2 ** N), dtype=np.complex128)
    for g, b in zip(gammas, betas):
        psi *= np.exp(-1j * g * prob.En)
        c, s = math.cos(b), -1j * math.sin(b)                       # RX(2b) = cos b I - i sin b X on every qubit
        T = psi.reshape((2,) * N)
        for ax in range(N):
            T = c * T + s * np.flip(T, axis=ax)
        psi = T.reshape(-1)
    return psi


def energy(prob, params):
    p = len(params) // 2
    pr = np.abs(evolve(prob, params[:p], params[p:])) ** 2
    return float(pr @ prob.En)


def train(prob: XProblem, p_max=3, maxiter=150, grid=12, x0=None):
    if x0 is None:
        g = np.linspace(0.05, 2 * math.pi, grid)
        b = np.linspace(0.05, math.pi / 2, grid)
        best = min(((energy(prob, np.array([gg, bb])), gg, bb) for gg in g for bb in b))
        x0 = np.array([best[1], best[2]])
    out = []
    from .subspace import interp
    for p in range(1, p_max + 1):
        if p > 1:
            x0 = interp(x0)
        x0 = minimize(lambda x: energy(prob, x), x0, method="L-BFGS-B", options=dict(maxiter=maxiter)).x
        pr = np.abs(evolve(prob, x0[:p], x0[p:])) ** 2
        out.append(dict(p=p, params=x0.copy(), P_valid=float(pr[prob.valid].sum()),
                        P_optimal=float(pr[prob.optimal].sum())))
    return out
