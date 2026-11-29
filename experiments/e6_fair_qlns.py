"""E6: cost-fair Q-LNS.  Does XY-QAOA beat classical window solvers once training is paid for?

E2 compared XY-QAOA windows (trained per window, 32 samples) with random windows (32 samples) and counted only
the samples.  Here every solver is charged its full number of cost-function queries (lns.py docstring), and two
new arms remove or match the training cost:

* qaoa_fixed      - angles trained ONCE on 30 windows from the three application datasets (no Zuni data), then
                    reused unchanged: every window costs 32 shots, like the classical controls
* random_matched  - random sampling given the SAME per-window budget as the per-window-trained QAOA
* local           - classical stochastic local search, 32 cost evaluations per window

Instances: the same 200 Zuni sub-problems as E2 (same seed and draw order), inertia criterion, k = 6, p = 2,
from the spectral start (as E2) and from one random start.  Plus the five full-size datasets of E5.
"""
import numpy as np
import pandas as pd
from common import SEED, classical, data, dissim, objective, prepare, qlns, save, save_json, solve_objective

from qseriate.lns import SHOTS_PER_EXPECTATION
from qseriate.subspace import perm_space, train_shared_angles

K, P, SHOTS, OBJ = 6, 2, 32, "inertia"
SIZES, PER_SIZE = (8, 12, 16, 20), 50
TRAIN_SETS = ["munsingen", "mississippi", "farah"]                # no ground truth, never used as test data
LARGE = ["farah", "mississippi", "zuni", "munsingen", "bornholm"]


def shared_angles():
    """30 training windows: 10 random window positions x random orders on each application dataset."""
    sp, rng, costs = perm_space(K), np.random.default_rng(SEED + 7), []
    for key in TRAIN_SETS:
        _, D = prepare(data.load(key))
        for _ in range(10):
            order = rng.permutation(len(D))
            costs.append(sp.window_costs(D, order, int(rng.integers(0, len(D) - K + 1)), OBJ))
    params, evals = train_shared_angles(sp, costs, p=P, grid=8, maxiter=200)
    return params, evals, len(costs)


def run_arms(D, start, seed, params, with_trained=True):
    res = {}
    if with_trained:
        res["qaoa"] = qlns(D, start, k=K, solver="qaoa", shots=SHOTS, p=P, seed=seed, objective=OBJ)
        per_window = int(np.ceil(res["qaoa"][1]["budget_total"] / res["qaoa"][1]["windows"]))
        res["random_matched"] = qlns(D, start, k=K, solver="random", shots=per_window, seed=seed, objective=OBJ)
    res["qaoa_fixed"] = qlns(D, start, k=K, solver="qaoa_fixed", shots=SHOTS, seed=seed, objective=OBJ,
                             params=params)
    res["random"] = qlns(D, start, k=K, solver="random", shots=SHOTS, seed=seed, objective=OBJ)
    res["local"] = qlns(D, start, k=K, solver="local", shots=SHOTS, seed=seed, objective=OBJ)
    res["exact"] = qlns(D, start, k=K, solver="exact", seed=seed, objective=OBJ)
    return res


def rows_for(res, D, ref_order, extra, true_rank=None):
    vals = {s: objective(o, D, OBJ) for s, (o, _) in res.items()}
    best = min(min(vals.values()), objective(ref_order, D, OBJ))
    out = []
    for s, (o, info) in res.items():
        row = dict(**extra, solver=s, value=vals[s], best=best, gap_pct=100 * (vals[s] - best) / abs(best),
                   at_best=bool(vals[s] <= best + 1e-9 * abs(best)), windows=info["windows"],
                   budget_total=info["budget_total"], budget_per_window=info["budget_total"] / info["windows"],
                   train_evals=info["train_evals"], mean_window_P_opt=info["mean_window_P_opt"],
                   seconds=info["seconds"])
        if true_rank is not None:
            from qseriate.metrics import agreement
            row.update(agreement(o, true_rank))
        out.append(row)
    return out


def main():
    params, train_evals, n_train = shared_angles()
    meta = dict(params=list(np.round(params, 6)), train_windows=n_train, train_expectation_evals=int(train_evals),
                train_budget_queries=int(train_evals * SHOTS_PER_EXPECTATION), shots_per_expectation=SHOTS_PER_EXPECTATION,
                k=K, p=P, shots=SHOTS, objective=OBJ, train_sets=TRAIN_SETS)
    save_json(meta, "e6_shared_angles")
    print("shared angles", meta, flush=True)

    z = data.zuni()
    rng = np.random.default_rng(SEED)                               # identical draws to E2
    rows = []
    for n in SIZES:
        for r in range(PER_SIZE):
            sub = z.subset(rng.choice(z.n, n, replace=False))
            D = dissim.brainerd_robinson(sub.counts)
            ref = solve_objective(D, OBJ, restarts=100, seed=r)
            starts = dict(spectral=classical.spectral_order(D), random=np.random.default_rng(1000 + r).permutation(n))
            for sname, st in starts.items():
                res = run_arms(D, st, r, params, with_trained=(sname == "spectral"))
                rows += rows_for(res, D, ref, dict(instance=f"n{n}-{r:02d}", n=n, start=sname), sub.true_rank)
        print("size", n, "done", flush=True)
    save(pd.DataFrame(rows), "e6_fair_qlns_zuni")

    big = []
    for key in LARGE:
        sub, D = prepare(data.load(key))
        spec = classical.spectral_order(D)
        ref = solve_objective(D, OBJ, restarts=300, seed=SEED, inits=[spec])
        starts = dict(spectral=spec, **{f"random{s}": np.random.default_rng(100 + s).permutation(sub.n) for s in (0, 1)})
        for sname, st in starts.items():
            res = run_arms(D, st, SEED, params, with_trained=False)
            big += rows_for(res, D, ref, dict(dataset=key, n=sub.n, start=sname), sub.true_rank)
        print(key, "done", flush=True)
    save(pd.DataFrame(big), "e6_fair_qlns_large")


if __name__ == "__main__":
    main()
