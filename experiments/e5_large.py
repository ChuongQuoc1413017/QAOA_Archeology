"""E5: hybrid Q-LNS on the large datasets (16-77 assemblages), against the random-sampling and exact
window controls and the best classical heuristic, from a spectral start and from random starts."""
import numpy as np
import pandas as pd
from common import SEED, agreement, classical, data, objective, prepare, qlns, save, solve_objective

KEYS = ["farah", "mississippi", "zuni", "munsingen", "bornholm"]
SEEDS = (0, 1)


def main():
    rows = []
    for key in KEYS:
        sub, D = prepare(data.load(key))
        starts = {"spectral": classical.spectral_order(D)}
        for s in SEEDS:
            starts[f"random{s}"] = np.random.default_rng(100 + s).permutation(sub.n)
        for obj in ("inertia", "path"):
          ref_order = solve_objective(D, obj, restarts=300, seed=SEED, inits=[starts["spectral"]])
          ref = objective(ref_order, D, obj)
          for sname, start in starts.items():
            for solver in ["qaoa", "random", "exact"]:
                ks = (5, 6, 7) if (solver == "qaoa" and sname == "spectral" and obj == "inertia") else (6,)
                for k in ks:
                    o, info = qlns(D, start, k=k, solver=solver, shots=32, p=2, seed=SEED, objective=obj)
                    L = objective(o, D, obj)
                    row = dict(dataset=key, objective=obj, n=sub.n, start=sname, solver=solver, k=k, value=L,
                               start_value=info["history"][0], best_known=ref, gap_pct=100 * (L - ref) / abs(ref),
                               sweeps=len(info["history"]) - 1, windows=info["windows"], seconds=info["seconds"],
                               shots_total=info["shots_total"], mean_window_P_opt=info["mean_window_P_opt"])
                    if sub.true_rank is not None:
                        row.update(agreement(o, sub.true_rank))
                    rows.append(row)
            print(key, obj, sname, "done", flush=True)
          ref_row = dict(dataset=key, objective=obj, n=sub.n, start="-", solver="classical local search x300",
                         k=np.nan, value=ref, best_known=ref, gap_pct=0.0)
          if sub.true_rank is not None:
              ref_row.update(agreement(ref_order, sub.true_rank))
          rows.append(ref_row)
    save(pd.DataFrame(rows), "e5_qlns_large")


if __name__ == "__main__":
    main()
