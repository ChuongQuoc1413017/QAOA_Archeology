"""Seriation accuracy by the independence of the reference order (added in revision).

Each referenced dataset is assigned to a group by how its reference order was built:
  independent  - stratigraphy or dated periods, built without the counts being seriated (Nelson, Compiegne, Boves)
  dependent    - built from the same finds: Zuni mean ceramic dates are computed from the seriated counts, and the
                 Bornholm sub-periods are typological
  uncertain    - Merzbach house-generation phases (independence not established)
Reads ../../results/e1_benchmarks.csv (experiment E1) and writes results/reference_groups.csv with the |tau_b| of each
method per dataset and the mean per group.

Run:  python reference_groups.py
"""
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
E1 = os.path.join(HERE, "..", "..", "results", "e1_benchmarks.csv")
OUT = os.path.join(HERE, "results")

GROUP = {"nelson": "independent", "compiegne": "independent", "boves": "independent",
         "zuni": "dependent", "bornholm": "dependent", "merzbach": "uncertain"}
METHODS = ["CA", "Spectral", "OLO", "Path optimum", "Linear optimum", "Inertia optimum", "Q-LNS (XY-QAOA, inertia)"]


def main():
    d = pd.read_csv(E1)
    d = d[d.dataset.isin(GROUP) & d.method.isin(METHODS)]
    wide = d.pivot_table(index="dataset", columns="method", values="abs_tau_b")[METHODS]
    wide.insert(0, "group", wide.index.map(GROUP))
    means = wide.groupby("group")[METHODS].mean()
    means.index = [f"mean ({g})" for g in means.index]
    out = pd.concat([wide.drop(columns="group"), means])
    out.to_csv(os.path.join(OUT, "reference_groups.csv"))
    print(out.round(2).to_string())


if __name__ == "__main__":
    main()
