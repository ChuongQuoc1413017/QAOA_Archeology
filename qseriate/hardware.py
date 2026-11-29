"""Hardware-ready XY-QAOA circuits in Qiskit (n^2 qubits, n <= 4 in practice).

Differences from the simulation study, forced by real devices:

* Start state: one valid ordering (a computational basis state, X gates only) instead of the uniform
  superposition over all n! orderings, whose preparation on 16 qubits would cost far more than the QAOA itself.
* Cost layer: only the seriation criterion (the one-hot penalty terms are constant on valid orderings and the XY
  mixer never leaves them in the noise-free case), scaled to a unit range.
* Swap mixer: each 4-qubit exchange exp(-i beta (|1100><0011| + h.c.)) is a PauliEvolutionGate of 8 commuting
  Pauli strings, so its synthesis is exact.

Angles are trained noise-free on the exact 2^(n^2) statevector, then the fixed circuit is transpiled for a
device and sampled: on a calibrated noise model (qiskit-aer + qiskit_ibm_runtime fake backends) or, with the
user's own IBM Quantum account, on real hardware (SamplerV2).
"""
from __future__ import annotations

import itertools

import numpy as np
from qiskit import QuantumCircuit
from qiskit.circuit import ParameterVector
from qiskit.circuit.library import PauliEvolutionGate
from qiskit.quantum_info import SparsePauliOp, Statevector
from scipy.optimize import minimize

from .gate import qubo_to_ising, swap_mixer_wires
from .objectives import h_vector, objective
from .qubo import decode, encode


def _exchange_generator() -> SparsePauliOp:
    """|1100><0011| + h.c. on qargs [w0, w1, w2, w3] (Qiskit little-endian: qarg k = bit k of the index)."""
    G = np.zeros((16, 16))
    a, b = 0b0011, 0b1100                                     # w0=w1=1 (bits 0,1)  <->  w2=w3=1 (bits 2,3)
    G[a, b] = G[b, a] = 1.0
    return SparsePauliOp.from_operator(G)


GEN = _exchange_generator()


def objective_ising(D, n, name):
    """Ising (h, J) of F(x) = sum_{i<j} d_ij sum_{t != u} h(|t-u|) x_it x_ju, scaled so that F spans [0, 1] over
    the valid orderings.  On valid orderings it equals the seriation criterion up to that affine map."""
    H = h_vector(name, n)
    N = n * n
    U = np.zeros((N, N))
    for i, j in itertools.combinations(range(n), 2):
        for t in range(n):
            for u in range(n):
                if t != u:
                    a, b = sorted((i * n + t, j * n + u))
                    U[a, b] += D[i, j] * H[abs(t - u)]
    vals = np.array([objective(np.array(p), D, name) for p in itertools.permutations(range(n))])
    span = float(np.ptp(vals)) or 1.0
    h, J, _ = qubo_to_ising(U / span, 0.0)
    return h, J, vals


def xy_qaoa_circuit(n, h, J, p, start_order):
    gam, bet = ParameterVector("g", p), ParameterVector("b", p)
    N = n * n
    qc = QuantumCircuit(N)
    for k, bit in enumerate(encode(start_order, n)):
        if bit:
            qc.x(k)
    wires = swap_mixer_wires(n)
    for layer in range(p):
        for k in range(N):
            if h[k]:
                qc.rz(2 * gam[layer] * h[k], k)
        for (a, b), w in J.items():
            qc.rzz(2 * gam[layer] * w, a, b)
        for w in wires:
            qc.append(PauliEvolutionGate(GEN, time=bet[layer]), list(w))
    return qc, list(gam) + list(bet)


def order_distribution(probs_or_counts, n):
    """Map a {bitstring: weight} dict (Qiskit order: qubit 0 = rightmost character) to valid orderings."""
    out, invalid = {}, 0.0
    tot = sum(probs_or_counts.values())
    for s, w in probs_or_counts.items():
        x = np.array([int(ch) for ch in s[::-1]])
        order, ok = decode(x, n)
        if ok:
            key = tuple(int(v) for v in order)
            out[key] = out.get(key, 0.0) + w / tot
        else:
            invalid += w / tot
    return out, invalid


def summarise(dist, invalid, D, name):
    vals = {o: objective(np.array(o), D, name) for o in itertools.permutations(range(len(D)))}
    best = min(vals.values())
    p_opt = sum(w for o, w in dist.items() if np.isclose(vals[o], best))
    p_valid = 1 - invalid
    return dict(P_valid=p_valid, P_optimal=p_opt, P_optimal_given_valid=p_opt / p_valid if p_valid else np.nan)


def train(qc, params, n, vals, p, grid=10, seed=0):
    """Minimise the mean scaled cost of the valid outcomes, noise-free, on the exact statevector."""
    cn = (vals - vals.min()) / (np.ptp(vals) or 1.0)
    perms = list(itertools.permutations(range(n)))
    idx = np.array([int("".join(map(str, encode(np.array(o), n)[::-1])), 2) for o in perms])

    def f(x):
        pr = Statevector(qc.assign_parameters(dict(zip(params, x)))).probabilities()
        return float(pr[idx] @ cn / max(pr[idx].sum(), 1e-12))

    g = np.linspace(0.1, 2 * np.pi, grid)
    b = np.linspace(0.05, np.pi / 2, grid)
    best = min(((f(np.r_[[gg] * p, [bb] * p]), gg, bb) for gg in g for bb in b))
    x0 = np.r_[[best[1]] * p, [best[2]] * p]
    res = minimize(f, x0, method="Nelder-Mead", options=dict(maxiter=400 * p, xatol=1e-4, fatol=1e-6))
    return res.x, float(res.fun)
