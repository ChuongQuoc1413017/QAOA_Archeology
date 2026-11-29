"""Gate-level QAOA circuits in PennyLane (n^2 qubits): X-mixer and XY permutation-swap mixer,
compilation to a native gate set, and Pauli-trajectory noise simulation.  Practical for n <= 4.
"""
from __future__ import annotations

import itertools
import math
import time

import numpy as np
import pennylane as qml
from pennylane import numpy as pnp

from .qubo import decode, qubo_energy


def all_bitstrings(N):
    idx = np.arange(2 ** N)[:, None]
    return ((idx >> (N - 1 - np.arange(N))) & 1).astype(int)       # wire 0 = most significant bit


def qubo_to_ising(U, const):
    N = len(U)
    h = np.zeros(N)
    J = {}
    c = const
    for a in range(N):
        if U[a, a]:
            c += U[a, a] / 2
            h[a] -= U[a, a] / 2
        for b in range(a + 1, N):
            w = U[a, b]
            if w:
                c += w / 4
                h[a] -= w / 4
                h[b] -= w / 4
                J[(a, b)] = J.get((a, b), 0) + w / 4
    return h, J, c


def swap_mixer_wires(n):
    """Position pair (t,t') OUTER, item pair (i,j) inner: for fixed (t,t') the gates commute on the
    valid subspace and multiply to exp(-i beta P_tt') exactly (see qseriate.subspace)."""
    return [(i * n + t, j * n + tp, i * n + tp, j * n + t)
            for t, tp in itertools.combinations(range(n), 2) for i, j in itertools.combinations(range(n), 2)]


def swap_mixer_gate(beta, w):
    """exp(-i beta (|1100><0011| + h.c.)).  DoubleExcitation alone is a REAL Givens rotation that drifts
    towards a fixed labelling; conjugating with S on one wire gives the Hermitian swap generator."""
    qml.S(wires=w[0])
    qml.DoubleExcitation(2 * beta, wires=list(w))
    qml.adjoint(qml.S(wires=w[0]))


def make_qaoa(U, const, mixer="x", n=None):
    N = len(U)
    scale = np.abs(U).max()
    h, J, c = qubo_to_ising(U / scale, const / scale)
    obs = [qml.PauliZ(k) for k in range(N) if h[k]] + [qml.PauliZ(a) @ qml.PauliZ(b) for (a, b) in J]
    coeffs = [h[k] for k in range(N) if h[k]] + list(J.values())
    H_C = qml.Hamiltonian(coeffs, obs)
    dev = qml.device("lightning.qubit", wires=N)
    if mixer == "xy":
        valid = np.array([decode(b, n)[1] for b in all_bitstrings(N)], dtype=float)
        psi0 = valid / np.sqrt(valid.sum())
        swaps = swap_mixer_wires(n)

    def layers(params):
        if mixer == "x":
            for k in range(N):
                qml.Hadamard(k)
        else:
            qml.StatePrep(psi0, wires=range(N))
        for g, b in zip(params[0], params[1]):
            for k in range(N):
                if h[k]:
                    qml.RZ(2 * g * h[k], wires=k)
            for (a, bb), w in J.items():
                qml.IsingZZ(2 * g * w, wires=[a, bb])
            if mixer == "x":
                for k in range(N):
                    qml.RX(2 * b, wires=k)
            else:
                for w in swaps:
                    swap_mixer_gate(b, w)

    @qml.qnode(dev, diff_method="adjoint")
    def energy(params):
        layers(params)
        return qml.expval(H_C)

    @qml.qnode(dev)
    def probs(params):
        layers(params)
        return qml.probs(wires=range(N))

    return energy, probs, scale


def grid_init_p1(energy, gammas=np.linspace(0.05, 2.0, 14), betas=np.linspace(0.05, 1.5, 14)):
    E = [[float(energy(pnp.array([[g], [b]]))) for b in betas] for g in gammas]
    gi, bi = np.unravel_index(np.argmin(E), (len(gammas), len(betas)))
    return np.array([[gammas[gi]], [betas[bi]]])


def interp_init(params):
    p = params.shape[1]
    padded = np.concatenate([np.zeros((2, 1)), params, np.zeros((2, 1))], axis=1)
    return np.array([[(i / p) * padded[r, i] + ((p - i) / p) * padded[r, i + 1] for i in range(p + 1)]
                     for r in range(2)])


def train_qaoa(energy, init, steps=100, lr=0.05):
    params = pnp.array(init, requires_grad=True)
    opt = qml.AdamOptimizer(lr)
    for _ in range(steps):
        params = opt.step(energy, params)
    return np.array(params)


def qaoa_eval(P, U_path, n, opt_len):
    N = n * n
    B = all_bitstrings(N)
    valid = np.array([decode(b, n)[1] for b in B])
    E = qubo_energy(B, U_path, 0.0)
    opt = valid & np.isclose(E, opt_len)
    Pv = P[valid].sum()
    return dict(P_valid=float(Pv), P_optimal=float(P[opt].sum()),
                enrich_vs_random_valid=float(P[opt].sum() / (opt.sum() / valid.sum())),
                approx_ratio_given_valid=float((P[valid] @ E[valid]) / max(Pv, 1e-12) / opt_len))


def run_mixer_comparison(Dsub, opt_len, depths=(1, 2, 3), steps=100):
    """Train X- and XY-QAOA with the same protocol; return rows and the trained tapes."""
    from .qubo import seriation_qubo
    n = len(Dsub)
    U_pen, c_pen, _ = seriation_qubo(Dsub)
    U_path, _, _ = seriation_qubo(Dsub, A=0.0)
    rows, trained = [], {}
    for mixer, (U, c) in [("X", (U_pen, c_pen)), ("XY", (U_path, 0.0))]:
        energy, probs, _ = make_qaoa(U, c, mixer=mixer.lower(), n=n)
        params = None
        for p in depths:
            t = time.time()
            init = grid_init_p1(energy) if p == 1 else interp_init(params)
            params = train_qaoa(energy, init, steps=steps)
            P = np.array(probs(pnp.array(params)))
            rows.append(dict(mixer=mixer, p=p, seconds=round(time.time() - t, 1), **qaoa_eval(P, U_path, n, opt_len)))
            trained[(mixer, p)] = dict(tape=qml.workflow.construct_tape(probs)(pnp.array(params)),
                                       U_path=U_path, n=n, opt_len=opt_len, P_ideal=P, params=params)
    return rows, trained


# --------------------------------------------------------------------------- noise
NATIVE = {"CNOT", "RX", "RY", "RZ", "Hadamard", "S", "Adjoint(S)", "PhaseShift", "StatePrep"}
PAULIS = [qml.PauliX, qml.PauliY, qml.PauliZ]


def compile_native(tape):
    (t,), _ = qml.transforms.decompose(tape, gate_set=NATIVE)
    ops = t.operations
    assert all(len(op.wires) <= 2 for op in ops if op.name != "StatePrep")
    return ops


def noisy_trajectories(ops, p2, P_ideal, n_traj, rng, N):
    """Pauli-trajectory sampling of depolarising noise: p2 after CNOTs, p2/10 after 1-qubit gates."""
    p1 = p2 / 10
    tapes, n_clean = [], 0
    dev = qml.device("lightning.qubit", wires=N)
    for _ in range(n_traj):
        new, hit = [], False
        for op in ops:
            new.append(op)
            if op.name == "StatePrep":
                continue
            w = op.wires
            if rng.random() < (p2 if len(w) == 2 else p1):
                hit = True
                if len(w) == 1:
                    new.append(PAULIS[rng.integers(3)](w[0]))
                else:
                    a, b = divmod(int(rng.integers(1, 16)), 4)
                    if a:
                        new.append(PAULIS[a - 1](w[0]))
                    if b:
                        new.append(PAULIS[b - 1](w[1]))
        if hit:
            tapes.append(qml.tape.QuantumScript(new, [qml.probs(wires=range(N))]))
        else:
            n_clean += 1
    noisy = np.array(qml.execute(tapes, dev)) if tapes else np.zeros((0, len(P_ideal)))
    return np.vstack([np.tile(P_ideal, (n_clean, 1)), noisy])


def readout_noise(P, q, N):
    T = P.reshape(P.shape[:-1] + (2,) * N)
    for ax in range(P.ndim - 1, P.ndim - 1 + N):
        T = (1 - q) * T + q * np.flip(T, axis=ax)
    return T.reshape(P.shape)


# --------------------------------------------------------------------------- resource counts
def cnot_count(n: int, p: int, mixer: str, objective: str = "path") -> int:
    """CNOTs per circuit (all-to-all connectivity; IsingZZ = 2 CNOTs, DoubleExcitation = 14 CNOTs).
    Matches the compiled n = 4 circuits exactly (checked in the notebook)."""
    path_zz = n * (n - 1) ** 2 if objective == "path" else n * (n - 1) * math.comb(n, 2)
    if mixer == "xy":
        return p * (14 * math.comb(n, 2) ** 2 + 2 * path_zz)
    if mixer == "xy_adj":                       # adjacent-position swaps only: (n-1) position pairs
        return p * (14 * (n - 1) * math.comb(n, 2) + 2 * path_zz)
    return p * 2 * (n * n * (n - 1) + path_zz)

