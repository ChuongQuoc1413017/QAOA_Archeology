"""E14: harder versions of the REAL datasets (review follow-up; no synthetic data).

Difficulty is raised in two archaeologically meaningful ways, 20 replicates each, on the five count datasets with
an independent chronology (Nelson, Merzbach, Compiegne, Boves, Zuni):

* smaller samples   - binomial thinning of every sherd count to a fraction f in {1, 0.5, 0.25, 0.1, 0.05}
                      (assemblages left empty are dropped from that replicate);
* missing types     - keep a random fraction g in {1, 0.75, 0.5} of the artefact types (columns).

Methods: CA, spectral, path optimum, inertia optimum; score = |Kendall tau_b| with the known order.
"""
import numpy as np
import pandas as pd
from common import SEED, agreement, classical, data, dissim, save, solve_objective

KEYS = ["nelson", "merzbach", "compiegne", "boves", "zuni"]
FRACS = (1.0, 0.5, 0.25, 0.1, 0.05)
TYPES = (1.0, 0.75, 0.5)
REPS = 20


def main():
    rng = np.random.default_rng(SEED + 14)
    rows = []
    for key in KEYS:
        ds = data.load(key)
        X0 = ds.counts.to_numpy().astype(int)
        for g in TYPES:
            for f in FRACS:
                for r in range(REPS if (f < 1 or g < 1) else 1):
                    cols = np.sort(rng.choice(X0.shape[1], max(2, int(round(g * X0.shape[1]))), replace=False))
                    X = rng.binomial(X0[:, cols], f) if f < 1 else X0[:, cols]
                    keep = X.sum(1) > 0
                    X = X[keep][:, X[keep].sum(0) > 0]
                    truth = np.asarray(ds.true_rank)[keep]
                    if len(X) < 4 or len(np.unique(truth)) < 2:
                        continue
                    D = dissim.brainerd_robinson(pd.DataFrame(X))
                    R = 20 if len(D) <= 20 else 8
                    for m, o in [("CA", classical.ca_order(pd.DataFrame(X))), ("Spectral", classical.spectral_order(D)),
                                 ("Path optimum", solve_objective(D, "path", restarts=R, seed=r)),
                                 ("Inertia optimum", solve_objective(D, "inertia", restarts=R, seed=r))]:
                        rows.append(dict(dataset=key, type_frac=g, sample_frac=f, replicate=r, n=len(D),
                                         sherds=int(X.sum()), method=m, **agreement(o, truth)))
        print(key, "done", flush=True)
    save(pd.DataFrame(rows), "e14_difficulty")


if __name__ == "__main__":
    main()
