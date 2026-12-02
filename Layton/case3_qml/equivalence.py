"""Confidence intervals and non-superiority framing for the Case 3 comparisons (added in revision).

For each task, the primary comparison is the quantum-kernel SVM minus the RBF-SVM (the classical model of the same
family). Its paired difference over the 50 test folds gets a 95% confidence interval from the corrected resampled
t-test (Nadeau & Bengio 2003), with the same n_train/n_test convention as benchmark.py. The three primary p-values are
Holm-corrected. Secondary comparisons (quantum kernel minus the best classical model of each task) are reported
without correction. The smallest difference of interest is 0.05 balanced accuracy (about one find in twenty).

Run after benchmark.py and sensitivity_bandwidth.py:  python equivalence.py
Writes results/equivalence.csv.
"""
import os

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results")
DELTA = 0.05
CLASSICAL = ["LDA", "Logistic regression", "k-NN", "Random forest", "RBF-SVM"]


def corrected_ci(diff, n_train, n_test, level=0.95):
    J = len(diff)
    m = diff.mean()
    se = np.sqrt(diff.var(ddof=1) * (1 / J + n_test / n_train))
    t = stats.t.ppf(0.5 + level / 2, J - 1)
    p = 2 * stats.t.sf(abs(m / se), J - 1)
    return m, m - t * se, m + t * se, p


def holm(p):
    p = np.asarray(p, float)
    order = np.argsort(p)
    adj = np.empty_like(p)
    running = 0.0
    for k, i in enumerate(order):
        running = max(running, (len(p) - k) * p[i])
        adj[i] = min(1.0, running)
    return adj


def main():
    f = pd.read_csv(os.path.join(OUT, "fold_scores.csv"))
    e = pd.read_csv(os.path.join(OUT, "fold_scores_extended_bandwidth.csv"))
    e["model"] = "Quantum kernel SVM (extended grid)"
    f = pd.concat([f, e], ignore_index=True)
    rows = []
    for task, g in f.groupby("task", sort=False):
        ntr, nte = g.n_train.iloc[0], g.n_test.iloc[0]
        wide = g.pivot_table(index="fold", columns="model", values="bal_acc")
        best = wide[CLASSICAL].mean().idxmax()
        for q in ["Quantum kernel SVM", "Quantum kernel SVM (extended grid)"]:
            for c, role in (("RBF-SVM", "primary" if q == "Quantum kernel SVM" else "sensitivity"),
                            (best, "secondary")):
                if role == "secondary" and c == "RBF-SVM":
                    continue
                d = (wide[q] - wide[c]).dropna()
                m, lo, hi, p = corrected_ci(d, ntr, nte)
                rows.append(dict(task=task, quantum=q, classical=c, role=role, mean_diff=m, ci_low=lo, ci_high=hi,
                                 p=p, excludes_gain_ge_delta=hi < DELTA))
    df = pd.DataFrame(rows)
    prim = df.role == "primary"
    df["p_holm"] = np.nan
    df.loc[prim, "p_holm"] = holm(df.loc[prim, "p"])
    df.to_csv(os.path.join(OUT, "equivalence.csv"), index=False)
    print(df.round(3).to_string(index=False))


if __name__ == "__main__":
    main()
