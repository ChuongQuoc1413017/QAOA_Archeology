"""Simulated VQE for CuCl (def2-SVP orbitals) in CAS(4,4) [8 qubits] and CAS(6,6) [12 qubits].

Ansatz: Hartree-Fock reference + all spin-conserving single and double excitations (qml.AllSinglesDoubles,
a UCCSD-type product ansatz). Noiseless statevector (lightning.qubit, adjoint gradients), L-BFGS-B from zero.
Target: CASCI energy in the same active space (exact for that Hamiltonian).

Also reports what a hardware run would need: Pauli terms, 1-norm lambda of the qubit Hamiltonian, the naive
shot count for chemical accuracy (1.6 mHa) N ~ (lambda / eps)^2 (an upper bound; measurement grouping lowers it),
two-qubit gate count after decomposition, and the classical CASCI time for the same answer.
Writes results/vqe.csv.
"""
import os
import time

import numpy as np
import pandas as pd
import pennylane as qml
from pennylane import numpy as pnp
from scipy.optimize import minimize

from chem_common import active_integrals, casci_energy, cucl, mean_field, to_pennylane

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
EPS = 1.6e-3
RUNS = [(2.05, 4, 4), (3.0, 4, 4), (4.5, 4, 4), (2.05, 6, 6), (3.0, 6, 6), (4.5, 6, 6)]


def two_qubit_gates(tape_fn, params, wires):
    tape = qml.workflow.construct_tape(tape_fn)(params)
    (dec,), _ = qml.transforms.decompose(tape, gate_set={"CNOT", "RX", "RY", "RZ", "Hadamard", "PauliX",
                                                           "S", "Adjoint(S)", "PhaseShift", "GlobalPhase"})
    return sum(1 for op in dec.operations if len(op.wires) == 2), len(dec.operations)


def run(r, n_e, n_o):
    mf = mean_field(cucl(r))
    ecore, h1, eri, _ = active_integrals(mf, n_o, n_e)
    H, _ = to_pennylane(ecore, h1, eri)
    nq = 2 * n_o
    t = time.perf_counter(); e_cas = casci_energy(mf, n_o, n_e); t_cas = time.perf_counter() - t
    hf = qml.qchem.hf_state(n_e, nq)
    singles, doubles = qml.qchem.excitations(n_e, nq)
    dev = qml.device("lightning.qubit", wires=nq)

    @qml.qnode(dev, diff_method="adjoint")
    def energy(p):
        qml.AllSinglesDoubles(p, wires=range(nq), hf_state=hf, singles=singles, doubles=doubles)
        return qml.expval(H)

    n_par = len(singles) + len(doubles)
    grad = qml.grad(energy)
    evals = {"n": 0}

    def f(x):
        evals["n"] += 1
        return float(energy(pnp.array(x, requires_grad=True)))

    def g(x):
        return np.asarray(grad(pnp.array(x, requires_grad=True)), float)

    t = time.perf_counter()
    res = minimize(f, np.zeros(n_par), jac=g, method="L-BFGS-B", options=dict(maxiter=500, gtol=1e-7))
    t_vqe = time.perf_counter() - t
    coeffs = np.array([float(c) for c in H.terms()[0]])
    ops = H.terms()[1]
    lam = np.abs(coeffs[[not isinstance(o, qml.Identity) and len(o.wires) > 0 and o.name != "Identity"
                         for o in ops]]).sum()
    n2q, nops = two_qubit_gates(energy, pnp.array(res.x), range(nq))
    row = dict(r=r, cas=f"({n_e},{n_o})", qubits=nq, parameters=n_par, e_casci=e_cas, e_vqe=res.fun,
               err_mHa=1e3 * (res.fun - e_cas), within_chem_acc=bool(res.fun - e_cas < EPS),
               energy_evals=evals["n"], vqe_sim_s=t_vqe, casci_s=t_cas, pauli_terms=len(ops),
               one_norm=lam, shots_chem_acc_naive=(lam / EPS) ** 2, two_qubit_gates=n2q, total_gates=nops,
               hf_err_mHa=1e3 * (mf.e_tot - e_cas))
    print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items()})
    return row


def main():
    rows = [run(*x) for x in RUNS]
    pd.DataFrame(rows).to_csv(os.path.join(OUT, "vqe.csv"), index=False)


if __name__ == "__main__":
    main()
