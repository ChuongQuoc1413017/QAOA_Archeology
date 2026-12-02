"""Classical reference calculations for CuCl (def2-SVP) along the Cu-Cl stretch, with wall-clock times.

Methods: RHF; CCSD and CCSD(T) with frozen core; CASCI and CASSCF in (4e,4o), (6e,6o) and (10e,10o) active
spaces; and the exact-in-active-space ground state (CASCI = full CI in the active space), which is the target a
VQE in the same active space can at best reach.  Writes results/classical_refs.csv.
"""
import os
import time

import pandas as pd
from pyscf import cc, mcscf

from chem_common import cucl, mean_field

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")
os.makedirs(OUT, exist_ok=True)
DISTANCES = (1.85, 2.05, 2.3, 2.6, 3.0, 3.5, 4.5)
CAS = ((4, 4), (6, 6), (10, 10))


def timed(f):
    t = time.perf_counter(); v = f(); return v, time.perf_counter() - t


def main():
    rows = []
    for r in DISTANCES:
        mol = cucl(r)
        mf, t = timed(lambda: mean_field(mol))
        rows.append(dict(r=r, method="RHF", energy=mf.e_tot, seconds=t, nao=mol.nao))
        ncore = 0
        for ia in range(mol.natm):                         # frozen core: Cu [Ne] 3s3p -> 9 orbitals, Cl [Ne] -> 5
            ncore += {"Cu": 9, "Cl": 5}[mol.atom_symbol(ia)]
        mcc = cc.CCSD(mf, frozen=ncore)
        mcc.verbose = 0
        _, t = timed(mcc.kernel)
        rows.append(dict(r=r, method="CCSD", energy=mcc.e_tot, seconds=t, nao=mol.nao,
                         t1_diag=float(mcc.get_t1_diagnostic()) if hasattr(mcc, "get_t1_diagnostic") else None))
        et, t2 = timed(mcc.ccsd_t)
        rows.append(dict(r=r, method="CCSD(T)", energy=mcc.e_tot + et, seconds=t + t2, nao=mol.nao))
        for n_o, n_e in CAS:
            mc = mcscf.CASCI(mf, n_o, n_e); mc.verbose = 0
            (e, *_), t = timed(mc.kernel)
            rows.append(dict(r=r, method=f"CASCI({n_e},{n_o})", energy=e, seconds=t, nao=mol.nao))
            mc = mcscf.CASSCF(mf, n_o, n_e); mc.verbose = 0; mc.max_cycle_macro = 100
            (e, *_), t = timed(mc.kernel)
            rows.append(dict(r=r, method=f"CASSCF({n_e},{n_o})", energy=e, seconds=t, nao=mol.nao,
                             converged=bool(mc.converged)))
        print(f"r = {r:.2f} A done")
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "classical_refs.csv"), index=False)
    piv = df.pivot_table(index="r", columns="method", values="energy")
    print((piv - piv.loc[:, ["CCSD(T)"]].values).round(4).to_string())
    print(df.groupby("method").seconds.median().round(3).to_string())


if __name__ == "__main__":
    main()
