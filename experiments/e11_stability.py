"""E11: statistical stability of the QAOA results (review follow-up).

A. X- vs XY-mixer over 18 random 4-assemblage sub-problems (3 from each ground-truth dataset; E3 used one
   hand-picked subset per dataset), both criteria, depth p <= 3, plus 3 random-start training runs on one
   subset per dataset for each mixer.
B. 20 independent training runs (random p = 1 start, INTERP to p = 3) of XY-QAOA on the whole Compiegne (n = 5),
   Merzbach and Boves (n = 8) datasets, both criteria: mean, s.d. and 95 % interval of P(optimal).
"""
import math

import numpy as np
import pandas as pd
from common import SEED, data, prepare, save

from qseriate import xmixer
from qseriate.subspace import evaluate, perm_space, train_xy

GT = ["compiegne", "merzbach", "boves", "nelson", "zuni", "bornholm"]
OBJS = ("path", "inertia")


def rand_start(rng):
    return np.array([rng.uniform(0.05, 2 * math.pi), rng.uniform(0.05, math.pi / 2)])


def part_a():
    rng = np.random.default_rng(SEED + 11)
    sp = perm_space(4)
    rows = []
    for key in GT:
        sub, D = prepare(data.load(key))
        for s in range(3):
            pick = rng.choice(sub.n, 4, replace=False)
            Ds = D[np.ix_(pick, pick)]
            for obj in OBJS:
                c = sp.costs(Ds, obj)
                prob = xmixer.XProblem(Ds, obj)
                seeds = [None] + ([rand_start(rng) for _ in range(3)] if s == 0 else [])
                for k, x0 in enumerate(seeds):
                    for out in train_xy(sp, c, p_max=3, maxiter=150, grid=16, x0=x0):
                        ev = evaluate(sp, c, out["probs"])
                        rows.append(dict(dataset=key, subset=s, objective=obj, mixer="XY", start=k, p=out["p"],
                                         P_valid=1.0, P_optimal=ev["P_optimal"]))
                    for out in xmixer.train(prob, p_max=3, maxiter=40, grid=8, x0=x0):
                        rows.append(dict(dataset=key, subset=s, objective=obj, mixer="X", start=k, p=out["p"],
                                         P_valid=out["P_valid"], P_optimal=out["P_optimal"]))
        print("A:", key, "done", flush=True)
    d = pd.DataFrame(rows)
    d["random_valid"] = 2 / math.factorial(4)
    save(d, "e11_x_vs_xy_subsets")


def part_b():
    rng = np.random.default_rng(SEED + 12)
    rows = []
    for key in ["compiegne", "merzbach", "boves"]:
        sub, D = prepare(data.load(key))
        sp = perm_space(sub.n)
        for obj in OBJS:
            c = sp.costs(D, obj)
            for k in range(20):
                for out in train_xy(sp, c, p_max=3, maxiter=80, x0=rand_start(rng)):
                    ev = evaluate(sp, c, out["probs"])
                    rows.append(dict(dataset=key, n=sub.n, objective=obj, run=k, p=out["p"],
                                     P_optimal=ev["P_optimal"], enrichment=ev["enrichment"],
                                     energy=out["energy"]))
        print("B:", key, "done", flush=True)
    save(pd.DataFrame(rows), "e11_multistart")


if __name__ == "__main__":
    part_a()
    part_b()
