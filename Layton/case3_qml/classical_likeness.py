"""How classical is the quantum kernel at the bandwidths the tuning picks?

For each task, q and bandwidth s, compare the quantum-kernel Gram matrix with the best-matching Gaussian (RBF)
kernel exp(-gamma |x - y|^2) on the same angle-encoded inputs: report the Pearson correlation of off-diagonal
entries, maximised over gamma, and the SVM accuracy agreement is left to the main benchmark.
Writes results/classical_likeness.csv.
"""
import os

import numpy as np
import pandas as pd

from benchmark import OUT, Prep, load_tasks
from qkernel import kernel


def main():
    rows = []
    gammas = np.geomspace(1e-4, 1e2, 200)
    for task, (X, y, log) in load_tasks().items():
        for q in (4, 8):
            prep = Prep(q, log).fit(X)
            for s in (0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0):
                A = prep.angles(X, s)
                K = kernel(A, reps=2)
                iu = np.triu_indices(len(A), 1)
                kq = K[iu]
                d2 = ((A[:, None, :] - A[None, :, :]) ** 2).sum(-1)[iu]
                best_r, best_g = -1, None
                for g in gammas:
                    r = np.corrcoef(kq, np.exp(-g * d2))[0, 1]
                    if r > best_r:
                        best_r, best_g = r, g
                rows.append(dict(task=task, q=q, s=s, best_rbf_corr=round(best_r, 4), best_gamma=best_g,
                                 offdiag_mean=kq.mean()))
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "classical_likeness.csv"), index=False)
    print(df.pivot_table(index=["task", "q"], columns="s", values="best_rbf_corr").round(3).to_string())


if __name__ == "__main__":
    main()
