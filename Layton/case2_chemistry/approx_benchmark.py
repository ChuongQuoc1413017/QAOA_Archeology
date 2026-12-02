"""Approximate classical benchmark for the Case 2 active spaces (added in revision).

Question: on the active spaces where QPE was costed, does an approximate classical method already reach chemical
accuracy (1.6 mHa) cheaply? We use PySCF's selected configuration interaction (SCI, CIPSI-like selection with a
coefficient cut-off; pyscf.fci.selected_ci). For spaces small enough for exact CASCI we report the SCI error; for larger
spaces we report how the SCI energy converges as the selection cut-off is tightened, and the wall time.

DMRG (block2) was not run: it is not part of this environment.

Run inside the Case 2 virtual environment:  .venv/bin/python approx_benchmark.py
Writes results/approx_benchmark.csv.
"""
import os
import time

import pandas as pd
from pyscf import fci, mcscf

from chem_common import cucl, cucl4, mean_field

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
CHEM_ACC = 1.6e-3
CUTOFFS = (1e-3, 3e-4, 1e-4)
EXACT_MAX_DETS = 2e7          # run exact CASCI only below this many determinants
SYSTEMS = {
    "CuCl": (lambda: cucl(2.05, "def2-tzvp"), [(10, 10), (14, 14), (20, 20)]),
    "CuCl4^2-": (lambda: cucl4(), [(13, 9), (21, 13), (33, 25)]),
}


def ndets(ne, no, two_s):
    from math import comb
    na, nb = (ne + two_s) // 2, (ne - two_s) // 2
    return comb(no, na) * comb(no, nb)


def run_cas(mf, no, ne, solver=None):
    mc = mcscf.CASCI(mf, no, ne)
    mc.verbose = 0
    if solver is not None:
        mc.fcisolver = solver
    t = time.perf_counter()
    e = mc.kernel()[0]
    return e, time.perf_counter() - t


def main():
    rows = []
    for name, (build, spaces) in SYSTEMS.items():
        mol = build()
        mf = mean_field(mol)
        for ne, no in spaces:
            nd = ndets(ne, no, mol.spin)
            e_exact = t_exact = None
            if nd <= EXACT_MAX_DETS:
                e_exact, t_exact = run_cas(mf, no, ne)
            prev = None
            for cut in CUTOFFS:
                sci = fci.SCI(mol)
                sci.select_cutoff = cut
                sci.ci_coeff_cutoff = cut
                sci.max_memory = 12000
                if mol.spin:
                    sci.spin = mol.spin
                e, t = run_cas(mf, no, ne, sci)
                rows.append(dict(system=name, n_electrons=ne, n_orbitals=no, determinants=float(nd),
                                 method="SCI", cutoff=cut, energy=e, seconds=t,
                                 exact_energy=e_exact, exact_seconds=t_exact,
                                 error_vs_exact=(e - e_exact) if e_exact is not None else None,
                                 change_from_previous_cutoff=(e - prev) if prev is not None else None))
                prev = e
                print(f"{name} CAS({ne},{no}) dets {nd:.2e} cut {cut:g}: E {e:.6f}  {t:.1f}s"
                      + (f"  error {1e3 * (e - e_exact):+.3f} mHa (exact in {t_exact:.1f}s)" if e_exact is not None else ""),
                      flush=True)
            pd.DataFrame(rows).to_csv(os.path.join(OUT, "approx_benchmark.csv"), index=False)
    print("wrote results/approx_benchmark.csv")


if __name__ == "__main__":
    main()
