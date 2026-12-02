"""Adds physical-qubit estimates to the QPE resource table and draws the Case 2 figure.

Surface-code model as in Case 1: physical error 1e-3, threshold 1e-2, 1 us cycle, logical error per qubit per cycle
0.1 (p/p_th)^((d+1)/2), 1 % total failure budget, 2 d^2 physical qubits per logical qubit, factories excluded.
Classical exact frontier: CASCI/CASSCF with about 1e12 determinants, i.e. (24e,24o) (Vogiatzis et al. 2017).
"""
import os

import numpy as np
import pandas as pd

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
FRONTIER = 1.0e12


def distance(q, toffoli, tau=1e-5, p=1e-3, pth=1e-2, cycle=1e-6, budget=0.01):
    cycles = toffoli * tau / cycle
    for d in range(3, 201, 2):
        if q * cycles * 0.1 * (p / pth) ** ((d + 1) / 2) < budget:
            return d
    return np.nan


def main():
    df = pd.read_csv(os.path.join(OUT, "resource_estimate.csv"))
    df["code_distance_10us"] = [distance(q, t) for q, t in zip(df.logical_qubits, df.toffoli)]
    df["physical_qubits_data_10us"] = 2 * df.code_distance_10us ** 2 * df.logical_qubits
    df["beyond_exact_classical"] = df.determinants > FRONTIER
    df.to_csv(os.path.join(OUT, "resource_estimate.csv"), index=False)
    print(df[["system", "n_electrons", "n_orbitals", "determinants", "toffoli", "logical_qubits",
              "code_distance_10us", "physical_qubits_data_10us", "qpe_days_tau1us", "qpe_days_tau10us",
              "qpe_days_tau100us", "beyond_exact_classical"]].to_string(index=False))

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 3.8))
    for (name, g), m in zip(df.groupby("system"), ("o", "s")):
        a.plot(g.n_orbitals, g.determinants, m + "-", color="#2a7f62", label=f"{name}: determinants (exact CASCI)")
        b.plot(g.n_orbitals, g.qpe_days_tau10us, m + "-", color="#7b5ea7", label=f"{name}")
        b.fill_between(g.n_orbitals, g.qpe_days_tau1us, g.qpe_days_tau100us, color="#7b5ea7", alpha=0.15, lw=0)
    a.axhline(FRONTIER, color="#c0392b", ls="--", lw=1)
    a.text(10, FRONTIER * 3, "largest exact CAS to date ≈ (24e,24o), ~10¹² determinants", fontsize=7, color="#c0392b")
    a.set_yscale("log"); a.set_xlabel("active orbitals"); a.set_ylabel("determinants"); a.legend(fontsize=7, frameon=False)
    a.set_title("Exact classical cost grows combinatorially", fontsize=9)
    b.set_yscale("log"); b.set_xlabel("active orbitals"); b.set_ylabel("QPE run time (days)")
    b.axhline(1, color="0.6", ls=":", lw=0.8); b.text(9, 1.2, "1 day", fontsize=7, color="0.4")
    b.set_title("Fault-tolerant QPE (double factorization), 10 µs/Toffoli\nband: 1–100 µs", fontsize=9)
    b.legend(fontsize=7, frameon=False)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(OUT, f"fig_case2.{ext}"), dpi=300)


if __name__ == "__main__":
    main()
