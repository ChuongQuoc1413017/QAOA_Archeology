"""Sensitivity check: the quantum kernel chose the smallest bandwidth in the main grid (s = 0.1) in almost every
fold, i.e. it sat on the edge of its search space.  Re-run it with the grid extended downwards
(s in {0.01, 0.025, 0.05, 0.1, 0.25}) under the same nested CV, so the comparison is not limited by our grid.
Writes results/sensitivity_bandwidth.csv.
"""
import os

import numpy as np
import pandas as pd

from benchmark import OUT, corrected_ttest, fp_qk, grid, load_tasks, nested_cv

GRID = grid(C=[0.1, 1, 10, 100], s=[0.01, 0.025, 0.05, 0.1, 0.25])


def main():
    main_scores = pd.read_csv(os.path.join(OUT, "fold_scores.csv"))
    rows, out = [], []
    for task, (X, y, log) in load_tasks().items():
        r = nested_cv(X, y, log, "Quantum kernel SVM (extended bandwidth grid)", GRID, fp_qk(0))
        for x in r:
            x["task"] = task
        rows += r
        qk = np.array([x["bal_acc"] for x in sorted(r, key=lambda z: z["fold"])])
        rbf = main_scores[(main_scores.task == task) & (main_scores.model == "RBF-SVM")].sort_values("fold").bal_acc.to_numpy()
        d, t, p = corrected_ttest(qk, rbf, r[0]["n_train"], r[0]["n_test"])
        chosen = pd.Series([x["cfg"] for x in r]).str.extract(r"'s': ([0-9.]+)")[0].value_counts().to_dict()
        out.append(dict(task=task, bal_acc_mean=qk.mean(), bal_acc_std=qk.std(ddof=1),
                        minus_rbf_svm=d, t=t, p=p, chosen_s=chosen,
                        chosen_q=pd.Series([x["q"] for x in r]).value_counts().to_dict()))
    pd.DataFrame(rows).to_csv(os.path.join(OUT, "fold_scores_extended_bandwidth.csv"), index=False)
    res = pd.DataFrame(out)
    res.to_csv(os.path.join(OUT, "sensitivity_bandwidth.csv"), index=False)
    print(res.to_string(index=False))


if __name__ == "__main__":
    main()
