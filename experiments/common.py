"""Shared helpers for the experiment scripts. Every script writes CSV/JSON into results/."""
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
RESULTS = ROOT / "results"
RESULTS.mkdir(exist_ok=True)

from qseriate import classical, data, dissim  # noqa: E402
from qseriate.anneal import sa_seriation  # noqa: E402
from qseriate.lns import qlns  # noqa: E402
from qseriate.metrics import agreement  # noqa: E402
from qseriate.objectives import OBJECTIVES, objective, solve_objective  # noqa: E402

SEED = 2026


def prepare(ds, seed=SEED):
    """Shuffle rows (so no method sees the stored order) and compute the default dissimilarity."""
    perm = np.random.default_rng(seed).permutation(ds.n)
    sub = ds.subset(perm)
    return sub, dissim.default_dissimilarity(sub.counts, sub.kind)


METHODS = ["CA", "Spectral", "OLO", "Path optimum", "Linear optimum", "Inertia optimum",
           "QUBO + SA (path)", "QUBO + SA (inertia)", "Q-LNS (XY-QAOA, inertia)", "LNS (random, inertia)"]


def classical_suite(sub, D, sa=True, sa_reads=200, sa_sweeps=2000, lns=True, seed=0, restarts=100):
    """Run every method once. Returns {method: (order, seconds, info)}.

    "<objective> optimum" = exact for path with n <= 20, otherwise the best of `restarts` random-start
    local searches (no CA/spectral start, so it measures the objective, not the start)."""
    out = {}

    def run(name, f):
        t = time.time()
        r = f()
        order, info = (r if isinstance(r, tuple) else (r, {}))
        out[name] = (np.asarray(order), time.time() - t, info)

    run("CA", lambda: classical.ca_order(sub.counts))
    run("Spectral", lambda: classical.spectral_order(D))
    run("OLO", lambda: classical.olo_order(D))
    for obj in OBJECTIVES:
        run(f"{obj.capitalize()} optimum", lambda: solve_objective(D, obj, restarts=restarts, seed=seed))
    if sa and len(D) <= 20:
        for obj in ("path", "inertia"):
            def _sa(obj=obj):
                o, info = sa_seriation(D, reads=sa_reads, sweeps=sa_sweeps, seed=seed, objective=obj)
                return (o if o is not None else out["Spectral"][0]), dict(valid_reads=info["valid_reads"])
            run(f"QUBO + SA ({obj})", _sa)
    if lns and len(D) > 6:
        start = out["Spectral"][0]
        run("Q-LNS (XY-QAOA, inertia)", lambda: qlns(D, start, k=6, solver="qaoa", shots=32, p=2, seed=seed,
                                                     objective="inertia"))
        run("LNS (random, inertia)", lambda: qlns(D, start, k=6, solver="random", shots=32, seed=seed,
                                                  objective="inertia"))
    return out


def score_rows(sub, D, results, extra=None):
    vals = {obj: {m: objective(o, D, obj) for m, (o, _, _) in results.items()} for obj in OBJECTIVES}
    best = {obj: min(v.values()) for obj, v in vals.items()}
    rows = []
    for m, (o, sec, info) in results.items():
        row = dict(method=m, seconds=sec, **(extra or {}))
        for obj in OBJECTIVES:                                     # gap on each objective, % of |best|
            row[f"{obj}_value"] = vals[obj][m]
            row[f"{obj}_gap_pct"] = 100 * (vals[obj][m] - best[obj]) / abs(best[obj])
        if sub.true_rank is not None:
            row.update(agreement(o, sub.true_rank))
        for k in ("valid_reads", "mean_window_P_opt", "shots_total", "windows", "qubits_per_window"):
            if k in info:
                row[k] = info[k]
        rows.append(row)
    return rows


def save(df: pd.DataFrame, name: str):
    df.to_csv(RESULTS / f"{name}.csv", index=False)
    print(f"wrote results/{name}.csv ({len(df)} rows)")


def save_json(obj, name):
    (RESULTS / f"{name}.json").write_text(json.dumps(obj, indent=2, default=float))
