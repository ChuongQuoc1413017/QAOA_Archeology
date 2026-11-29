"""Grover-mixer QAOA (Bärtschi & Eidenbenz 2020) on the valid-ordering subspace.

The mixer is U_M(beta) = I - (1 - e^{-i beta}) |s><s|, with |s> the uniform superposition over all n! valid
orderings.  It never leaves the valid subspace, so, as for the XY mixer, the n^2-qubit circuit is simulated
exactly with n! amplitudes.  A known property, visible in the results: the output probability of an ordering
depends only on its cost value, so the method cannot separate orderings of equal cost.

Hardware note: each mixer layer needs the state preparation of |s> and its inverse (a superposition over
permutations), which is far deeper than the XY swap network; we compare the two only on solution quality.
"""
from __future__ import annotations

import math

import numpy as np
from scipy.optimize import minimize

from .subspace import PermSpace, interp


def evolve(space: PermSpace, c: np.ndarray, gammas, betas) -> np.ndarray:
    N = space.N
    psi = np.full(N, 1 / math.sqrt(N), dtype=np.complex128)
    for g, b in zip(gammas, betas):
        psi *= np.exp(-1j * g * c)
        psi -= (1 - np.exp(-1j * b)) * psi.mean()          # |s><s|psi> = mean(psi) in every component
    return psi


def energy(space: PermSpace, c: np.ndarray, params) -> float:
    p = len(params) // 2
    psi = evolve(space, c, params[:p], params[p:])
    return float(np.real(np.vdot(psi, c * psi)))


def _norm(c):
    c = np.asarray(c, float)
    return (c - c.min()) / (np.ptp(c) or 1.0)


def _fit(f, x0, maxiter):
    return minimize(f, x0, method="L-BFGS-B", options=dict(maxiter=maxiter))   # finite-difference gradient


def train(space: PermSpace, cost: np.ndarray, p_max: int = 3, maxiter: int = 200, grid: int = 16):
    """Grid search at p = 1, INTERP to deeper p, L-BFGS-B (same protocol as subspace.train_xy)."""
    cn = _norm(cost)
    gam = np.linspace(0.1, 3 * math.pi, grid)
    bet = np.linspace(0.05, 2 * math.pi, grid)             # Grover mixer is 2pi-periodic in beta
    best = min(((energy(space, cn, np.array([g, b])), g, b) for g in gam for b in bet))
    x0 = np.array([best[1], best[2]])
    out = []
    for p in range(1, p_max + 1):
        if p > 1:
            x0 = interp(x0)
        res = _fit(lambda x: energy(space, cn, x), x0, maxiter)
        x0 = res.x
        out.append(dict(p=p, params=x0.copy(), probs=np.abs(evolve(space, cn, x0[:p], x0[p:])) ** 2,
                        energy=float(res.fun), nit=int(res.nit)))
    return out


def train_shared(space: PermSpace, costs: list, p: int = 2, grid: int = 8, maxiter: int = 200):
    cns = [_norm(c) for c in costs]
    f = lambda x: float(np.mean([energy(space, cn, x) for cn in cns]))  # noqa: E731
    gam = np.linspace(0.1, 3 * math.pi, grid)
    bet = np.linspace(0.05, 2 * math.pi, grid)
    best = min(((f(np.array([g, b])), g, b) for g in gam for b in bet))
    x0 = np.array([best[1], best[2]])
    for q in range(1, p + 1):
        if q > 1:
            x0 = interp(x0)
        x0 = _fit(f, x0, maxiter).x
    return x0


def fixed_angle_probs(space: PermSpace, cost: np.ndarray, params: np.ndarray) -> np.ndarray:
    p = len(params) // 2
    return np.abs(evolve(space, _norm(cost), params[:p], params[p:])) ** 2
