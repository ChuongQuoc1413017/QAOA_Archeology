"""E7: stronger baselines.

A. Window solvers at a matched budget (Zuni, same 200 sub-problems as E2/E6, inertia, k = 6, spectral and random
   starts): transferred-angle XY-QAOA and Grover-mixer QAOA against three classical heuristics (stochastic
   local search, simulated annealing, steepest descent), random sampling and exact enumeration.  From the random
   start, the classical heuristics are also given 64-512 queries: how many classical queries match 32 shots?
B. Grover mixer vs XY mixer on whole problems (same datasets and Zuni instances as E3; exact subspace simulation).
C. Whole-problem classical baseline: simulated annealing on orderings (not on the one-hot QUBO).
"""
import numpy as np
import pandas as pd
from common import (SEED, agreement, classical, data, dissim, json, objective, prepare, qlns, save, save_json,
                    solve_objective, RESULTS)

from qseriate import grover
from qseriate.objectives import perm_sa
from qseriate.subspace import evaluate, perm_space

K, P, SHOTS, OBJ = 6, 2, 32, "inertia"
SIZES, PER_SIZE = (8, 12, 16, 20), 50
TRAIN_SETS = ["munsingen", "mississippi", "farah"]
BUDGETS = (32, 64, 128, 256, 512)
CLASSICAL = ("local", "sa", "steepest")


def training_windows():
    """Exactly the 30 windows E6 trained the XY angles on (same seed and draw order)."""
    sp, rng, costs = perm_space(K), np.random.default_rng(SEED + 7), []
    for key in TRAIN_SETS:
        _, D = prepare(data.load(key))
        for _ in range(10):
            order = rng.permutation(len(D))
            costs.append(sp.window_costs(D, order, int(rng.integers(0, len(D) - K + 1)), OBJ))
    return costs


def part_a(xy_params, gr_params):
    z = data.zuni()
    rng = np.random.default_rng(SEED)                               # identical draws to E2 / E6
    rows = []
    for n in SIZES:
        for r in range(PER_SIZE):
            sub = z.subset(rng.choice(z.n, n, replace=False))
            D = dissim.brainerd_robinson(sub.counts)
            ref = objective(solve_objective(D, OBJ, restarts=100, seed=r), D, OBJ)
            starts = dict(spectral=classical.spectral_order(D), random=np.random.default_rng(1000 + r).permutation(n))
            for sname, st in starts.items():
                arms = [("qaoa_fixed", SHOTS, xy_params), ("grover_fixed", SHOTS, gr_params), ("random", SHOTS, None),
                        ("exact", 0, None)]
                budgets = BUDGETS if sname == "random" else (SHOTS,)
                arms += [(c, b, None) for c in CLASSICAL for b in budgets]
                res = {}
                for solver, b, prm in arms:
                    o, info = qlns(D, st, k=K, solver=solver, shots=b or SHOTS, seed=r, objective=OBJ, params=prm)
                    res[(solver, b)] = (o, info)
                best = min(ref, *(objective(o, D, OBJ) for o, _ in res.values()))
                for (solver, b), (o, info) in res.items():
                    v = objective(o, D, OBJ)
                    rows.append(dict(instance=f"n{n}-{r:02d}", n=n, start=sname, solver=solver,
                                     budget=b if solver != "exact" else 720, value=v, best=best,
                                     gap_pct=100 * (v - best) / abs(best), at_best=bool(v <= best + 1e-9 * abs(best)),
                                     mean_window_P_opt=info["mean_window_P_opt"],
                                     **agreement(o, sub.true_rank)))
        print("A: size", n, "done", flush=True)
    save(pd.DataFrame(rows), "e7_window_baselines")


def part_b():
    rows = []
    for key in ["compiegne", "merzbach", "boves", "nelson"]:
        sub, D = prepare(data.load(key))
        sp = perm_space(sub.n)
        for obj in ("path", "inertia"):
            c = sp.costs(D, obj)
            p_max, it = (3, 30) if sub.n >= 10 else (4, 150)
            for out in grover.train(sp, c, p_max=p_max, maxiter=it, grid=8 if sub.n >= 9 else 16):
                ev = evaluate(sp, c, out["probs"]); ev.pop("top_order")
                rows.append(dict(part="full", dataset=key, objective=obj, n=sub.n, p=out["p"], **ev))
        print("B:", key, "done", flush=True)
    z = data.zuni()
    rng = np.random.default_rng(SEED + 1)                           # identical draws to E3 scaling
    for n in (4, 5, 6, 7, 8, 9):
        sp = perm_space(n)
        for r in range(10 if n < 9 else 3):
            Dz = dissim.brainerd_robinson(z.subset(rng.choice(z.n, n, replace=False)).counts)
            for obj in ("path", "inertia"):
                c = sp.costs(Dz, obj)
                for out in grover.train(sp, c, p_max=3, maxiter=100 if n < 9 else 60, grid=16 if n < 9 else 8):
                    ev = evaluate(sp, c, out["probs"]); ev.pop("top_order")
                    rows.append(dict(part="scaling", n=n, instance=r, objective=obj, p=out["p"], **ev))
        print("B: scaling n", n, "done", flush=True)
    save(pd.DataFrame(rows), "e7_grover_vs_xy")


def part_c():
    rows = []
    z = data.zuni()
    rng = np.random.default_rng(SEED)
    for n in SIZES:
        for r in range(PER_SIZE):
            sub = z.subset(rng.choice(z.n, n, replace=False))
            D = dissim.brainerd_robinson(sub.counts)
            ref = solve_objective(D, OBJ, restarts=100, seed=r)
            sa = perm_sa(D, OBJ, sweeps=200, restarts=4, seed=r)
            best = min(objective(ref, D, OBJ), objective(sa, D, OBJ))
            for m, o in [("Inertia optimum (local search x100)", ref), ("SA on orderings", sa)]:
                v = objective(o, D, OBJ)
                rows.append(dict(scope="zuni", instance=f"n{n}-{r:02d}", n=n, method=m,
                                 gap_pct=100 * (v - best) / abs(best), **agreement(o, sub.true_rank)))
    for key in ["farah", "mississippi", "zuni", "munsingen", "bornholm"]:
        sub, D = prepare(data.load(key))
        ref = solve_objective(D, OBJ, restarts=300, seed=SEED, inits=[classical.spectral_order(D)])
        sa = perm_sa(D, OBJ, sweeps=200, restarts=8, seed=SEED)
        best = min(objective(ref, D, OBJ), objective(sa, D, OBJ))
        for m, o in [("Inertia optimum (local search x300)", ref), ("SA on orderings", sa)]:
            v = objective(o, D, OBJ)
            row = dict(scope="large", dataset=key, n=sub.n, method=m, gap_pct=100 * (v - best) / abs(best))
            if sub.true_rank is not None:
                row.update(agreement(o, sub.true_rank))
            rows.append(row)
    save(pd.DataFrame(rows), "e7_perm_sa")
    print("C done", flush=True)


def main():
    xy_params = np.array(json.loads((RESULTS / "e6_shared_angles.json").read_text())["params"])
    gr_params = grover.train_shared(perm_space(K), training_windows(), p=P, grid=8, maxiter=200)
    save_json(dict(grover_params=list(np.round(gr_params, 6)), xy_params=list(xy_params)), "e7_shared_angles")
    print("grover shared angles", np.round(gr_params, 4), flush=True)
    part_a(xy_params, gr_params)
    part_c()
    part_b()


if __name__ == "__main__":
    main()
