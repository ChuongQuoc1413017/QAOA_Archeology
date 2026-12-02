"""Fault-tolerant resource estimate: quantum phase estimation (QPE) with a double-factorized Hamiltonian
(PennyLane `qml.estimator.DoubleFactorization`; double factorization as costed by Lee et al., PRX Quantum 2,
030305, 2021, building on von Burg et al., Phys. Rev. Research 3, 033055, 2021) for
growing active spaces of the two copper-chloride models, to chemical accuracy (1.6 mHa).

Next to each estimate: the number of determinants in the active space (what exact classical CASCI must handle)
and the run time on an error-corrected machine at 1, 10 and 100 microseconds per Toffoli (as in Case 1).
Writes results/resource_estimate.csv.
"""
import os
import time
from math import comb

import numpy as np
import pandas as pd
import pennylane as qml

from chem_common import active_integrals, cucl, cucl4, mean_field

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
SYSTEMS = {
    # name: (builder, list of (n_electrons, n_orbitals))
    "CuCl": (lambda: cucl(2.05, "def2-tzvp"), [(10, 10), (14, 14), (20, 20), (30, 30), (30, 40), (30, 60)]),
    "CuCl4^2-": (lambda: cucl4(), [(13, 9), (21, 13), (33, 17), (33, 25), (33, 35), (33, 50)]),
}
TOF_TIMES = (1e-6, 1e-5, 1e-4)


def n_determinants(n_e, n_o, two_s):
    na, nb = (n_e + two_s) // 2, (n_e - two_s) // 2
    return comb(n_o, na) * comb(n_o, nb)


def main():
    rows = []
    for name, (build, spaces) in SYSTEMS.items():
        mol = build()
        mf = mean_field(mol)
        print(f"{name}: {mol.nao} basis functions, {mol.nelectron} electrons, E(mean field) = {mf.e_tot:.6f}")
        for n_e, n_o in spaces:
            ecore, h1, eri, _ = active_integrals(mf, n_o, n_e)
            t = time.perf_counter()
            df = qml.estimator.DoubleFactorization(np.asarray(h1), np.asarray(eri), error=1.6e-3,
                                                   chemist_notation=True)
            row = dict(system=name, n_electrons=n_e, n_orbitals=n_o, spin_orbitals=2 * n_o,
                       determinants=float(n_determinants(n_e, n_o, mol.spin)),
                       one_norm=float(df.lamb), rank_r=int(df.rank_r), rank_m=float(df.rank_m),
                       toffoli=float(df.gates), logical_qubits=int(df.qubits), estimate_s=time.perf_counter() - t)
            for tau in TOF_TIMES:
                row[f"qpe_days_tau{int(tau * 1e6)}us"] = df.gates * tau / 86400
            rows.append(row)
            print(f"  CAS({n_e},{n_o}): determinants {row['determinants']:.2e}  Toffoli {row['toffoli']:.2e}  "
                  f"logical qubits {row['logical_qubits']}  lambda {row['one_norm']:.1f}  "
                  f"run time at 10 us/Toffoli {row['qpe_days_tau10us']:.2f} days")
    pd.DataFrame(rows).to_csv(os.path.join(OUT, "resource_estimate.csv"), index=False)


def check_notation():
    """The chemist-notation path and the PennyLane-notation path must give the same estimate."""
    from chem_common import to_pennylane
    mf = mean_field(cucl(2.05, "sto-3g"))
    ecore, h1, eri, _ = active_integrals(mf, 6, 6)
    _, two = to_pennylane(ecore, h1, eri)
    a = qml.estimator.DoubleFactorization(np.asarray(h1), np.asarray(eri), chemist_notation=True)
    b = qml.estimator.DoubleFactorization(np.asarray(h1), np.asarray(two), chemist_notation=False)
    print(f"notation check: chemist lambda {a.lamb:.6f} gates {a.gates}  |  PennyLane lambda {b.lamb:.6f} gates {b.gates}")


if __name__ == "__main__":
    check_notation()
    main()
