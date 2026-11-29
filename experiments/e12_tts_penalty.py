"""E12: classical time-to-solution and penalty sensitivity (review follow-up).

A. Time-to-solution in cost queries, on the E3 scaling instances (Zuni, n = 4-9, same draws): simulated
   annealing, tabu search and parallel tempering on orderings, and random sampling, each with 50 independent
   runs per budget; TTS99 = min over budgets.  Compared with the shots XY-QAOA (ideal, p = 1-3) needs for 99 %
   confidence of sampling the optimum once (E3), which EXCLUDES its training and state-preparation cost and is
   therefore a lower bound on the quantum side.
B. Penalty sensitivity of QUBO annealing: A = f x (provable bound of Proposition 1), f = 0.02-2, plus the
   heuristic rule used in E1, on the four small full datasets and 10 Zuni n = 8 instances, both criteria.
"""
import math

import numpy as np
import pandas as pd
from common import SEED, data, dissim, prepare, save

from qseriate import tts
from qseriate.anneal import sa_seriation
from qseriate.objectives import objective
from qseriate.qubo import penalty_bound
from qseriate.subspace import perm_space

SOLVERS = ("sa", "tabu", "pt", "random")
RUNS = 50


def instances():
    z = data.zuni()
    rng = np.random.default_rng(SEED + 1)                           # identical draws to E3 scaling
    for n in (4, 5, 6, 7, 8, 9):
        for r in range(10 if n < 9 else 3):
            yield n, r, dissim.brainerd_robinson(z.subset(rng.choice(z.n, n, replace=False)).counts)


def part_a():
    rows = []
    for n, r, D in instances():
        sp = perm_space(n)
        for obj in ("path", "inertia"):
            opt = float(sp.costs(D, obj).min())
            budgets = [int(b) for b in np.unique(np.geomspace(4, 8 * math.factorial(n), 14).round())]
            c = sp.costs(D, obj)
            q = float(np.isclose(c, opt).mean())                    # random sampling: exact, per query
            rows.append(dict(n=n, instance=r, objective=obj, solver="random", tts99=tts.tts99(1, q),
                             best_budget=1, success_at_best=q))
            for solver in SOLVERS[:3]:
                best = (np.inf, None, None)
                for B in budgets:
                    s = tts.success(D, obj, solver, B, RUNS, opt, seed=SEED + 100 * r + n)
                    t = tts.tts99(B, s)
                    if t < best[0]:
                        best = (t, B, s)
                    if s >= 0.99:
                        break
                rows.append(dict(n=n, instance=r, objective=obj, solver=solver, tts99=best[0],
                                 best_budget=best[1], success_at_best=best[2]))
        print("A: n", n, "instance", r, "done", flush=True)
    save(pd.DataFrame(rows), "e12_classical_tts")


def part_b():
    rows = []
    cases = [(key,) + prepare(data.load(key)) for key in ["compiegne", "merzbach", "boves", "nelson"]]
    z = data.zuni()
    rng = np.random.default_rng(SEED + 21)
    for r in range(10):
        sub = z.subset(rng.choice(z.n, 8, replace=False))
        cases.append((f"zuni8-{r}", sub, dissim.brainerd_robinson(sub.counts)))
    for key, sub, D in cases:
        for obj in ("path", "inertia"):
            sp = perm_space(len(D))
            opt = float(sp.costs(D, obj).min())
            bound = penalty_bound(D, obj)
            settings = [(f, f * bound) for f in (0.02, 0.05, 0.1, 0.25, 0.5, 1.0, 2.0)] + [("rule", None)]
            for f, A in settings:
                o, info = sa_seriation(D, reads=64, sweeps=1000, seed=SEED, objective=obj, A=A)
                v = objective(o, D, obj) if o is not None else np.nan
                rows.append(dict(case=key, n=len(D), objective=obj, factor=f, A=A, bound=bound,
                                 valid_reads=info["valid_reads"], gap_pct=100 * (v - opt) / abs(opt)))
        print("B:", key, "done", flush=True)
    save(pd.DataFrame(rows), "e12_penalty_sensitivity")


if __name__ == "__main__":
    part_b()
    part_a()
