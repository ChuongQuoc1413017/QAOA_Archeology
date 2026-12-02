"""Sensitivity of the Case 3 primary comparison to the random seed and to the feature dimension (added in revision).

Re-runs the nested cross-validation of benchmark.py for the quantum-kernel SVM and the RBF-SVM only (the primary
comparison), with the same tuning grids and folds structure:
  A. seeds 1, 7 and 42 (in addition to 2026 in benchmark.py), dimension chosen from {4, 8} in the inner loop;
  B. seed 2026 with the dimension fixed at 2 and at 6 (in addition to the {4, 8} grid).
For every run it reports the mean balanced accuracy of each model and the paired difference with its corrected
resampled 95 % confidence interval (Nadeau & Bengio 2003), as in equivalence.py.

Run:  python sensitivity_seeds_dims.py      (writes results/sensitivity_seeds_dims.csv)
"""
import os
import time

import numpy as np
import pandas as pd
from scipy import stats

import benchmark as bm

OUT = bm.OUT
RUNS = [("seed", s, (4, 8)) for s in (1, 7, 42)] + [("dimension", 2026, (q,)) for q in (2, 6)]
MODELS = ["RBF-SVM", "Quantum kernel SVM"]


def ci(diff, n_train, n_test):
    J = len(diff)
    m = diff.mean()
    se = np.sqrt(diff.var(ddof=1) * (1 / J + n_test / n_train))
    t = stats.t.ppf(0.975, J - 1)
    return m, m - t * se, m + t * se, 2 * stats.t.sf(abs(m / se), J - 1)


def main():
    tasks = bm.load_tasks()
    rows = []
    for kind, seed, qgrid in RUNS:
        bm.SEED, bm.Q_GRID = seed, qgrid
        for task, (X, y, log) in tasks.items():
            t0 = time.perf_counter()
            res = {}
            for name in MODELS:
                configs, fp = bm.MODELS[name]
                res[name] = pd.DataFrame(bm.nested_cv(X, y, log, name, configs, fp))
            a, b = res["Quantum kernel SVM"], res["RBF-SVM"]
            d = a.bal_acc.to_numpy() - b.bal_acc.to_numpy()
            m, lo, hi, p = ci(d, a.n_train.iloc[0], a.n_test.iloc[0])
            rows.append(dict(kind=kind, seed=seed, dims="/".join(map(str, qgrid)), task=task,
                             qk_bal_acc=a.bal_acc.mean(), rbf_bal_acc=b.bal_acc.mean(),
                             diff=m, ci_low=lo, ci_high=hi, p=p, seconds=time.perf_counter() - t0))
            print(f"{kind:9s} seed {seed:4d} dims {'/'.join(map(str, qgrid)):4s} {task:15s} "
                  f"QK {a.bal_acc.mean():.3f} RBF {b.bal_acc.mean():.3f} diff {m:+.3f} [{lo:+.3f}, {hi:+.3f}] "
                  f"({time.perf_counter() - t0:.0f} s)", flush=True)
            pd.DataFrame(rows).to_csv(os.path.join(OUT, "sensitivity_seeds_dims.csv"), index=False)


if __name__ == "__main__":
    main()
