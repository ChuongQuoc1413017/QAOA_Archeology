"""E1: every method on all nine datasets, bootstrap robustness, dissimilarity sensitivity."""
import numpy as np
import pandas as pd
from common import (SEED, agreement, classical, classical_suite, data, dissim, prepare, save, score_rows,
                    solve_objective)

B = 100


def bootstrap(sub, B=B, seed=SEED):
    """Counts: multinomial resampling of each assemblage. Incidence: resample the types (columns)."""
    rng = np.random.default_rng(seed)
    X = sub.counts.to_numpy()
    rows = []
    for b in range(B):
        if sub.kind == "counts":
            Xb = np.array([rng.multinomial(int(r.sum()), r / r.sum()) for r in X], float)
        else:
            Xb = X[:, rng.integers(0, X.shape[1], X.shape[1])]
        Xb = Xb[:, Xb.sum(0) > 0]
        if (Xb.sum(1) == 0).any():
            continue
        Db = dissim.default_dissimilarity(Xb, sub.kind)
        R = 20 if len(Db) <= 20 else 8
        for m, o in [("CA", classical.ca_order(Xb)), ("Spectral", classical.spectral_order(Db)),
                     ("OLO", classical.olo_order(Db)),
                     ("Path optimum", solve_objective(Db, "path", restarts=R, seed=b)),
                     ("Inertia optimum", solve_objective(Db, "inertia", restarts=R, seed=b))]:
            rows.append(dict(replicate=b, method=m, **agreement(o, sub.true_rank)))
    return pd.DataFrame(rows)


def main():
    ds = data.load_all()
    rows, boot, sens = [], [], []
    for key, d in ds.items():
        sub, D = prepare(d)
        res = classical_suite(sub, D)
        rows += score_rows(sub, D, res, extra=dict(dataset=key, n=sub.n, kind=sub.kind))
        print(key, "done", flush=True)
        if sub.true_rank is None:
            continue
        bt = bootstrap(sub)
        bt["dataset"] = key
        boot.append(bt)
        if sub.kind == "counts":                                    # dissimilarity sensitivity
            for metric, f in dissim.METRICS.items():
                Dm = f(sub.counts)
                for obj in ("path", "inertia"):
                    o = solve_objective(Dm, obj, restarts=50)
                    sens.append(dict(dataset=key, metric=metric, objective=obj, **agreement(o, sub.true_rank)))
    save(pd.DataFrame(rows), "e1_benchmarks")
    save(pd.concat(boot), "e1_bootstrap")
    save(pd.DataFrame(sens), "e1_dissimilarity_sensitivity")


if __name__ == "__main__":
    main()
