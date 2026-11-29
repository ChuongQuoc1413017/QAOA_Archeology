"""E3: XY-QAOA on full datasets (n = 5-10, i.e. 25-100-qubit circuits) by exact subspace simulation,
scaling of its advantage with n, and the gate-level X- vs XY-mixer comparison at n = 4."""
import numpy as np
import pandas as pd
from common import SEED, agreement, classical, data, dissim, prepare, save

from qseriate import gate
from qseriate.subspace import evaluate, perm_space, train_xy


def full_datasets():
    rows = []
    for key in ["compiegne", "merzbach", "boves", "nelson"]:
        sub, D = prepare(data.load(key))
        n = sub.n
        sp = perm_space(n)
        for obj in ("path", "inertia"):
          c = sp.costs(D, obj)
          p_max, it = (3, 30) if n >= 10 else (4, 150)
          for out in train_xy(sp, c, p_max=p_max, maxiter=it, grid=8 if n >= 9 else 16):
            ev = evaluate(sp, c, out["probs"])
            top = ev.pop("top_order")
            rows.append(dict(dataset=key, objective=obj, n=n, qubits=n * n, p=out["p"],
                             cnots=gate.cnot_count(n, out["p"], "xy", obj),
                             **ev, top_order_abs_tau_b=agreement(top, sub.true_rank)["abs_tau_b"],
                             gammas=list(np.round(out["params"][:out["p"]], 4)),
                             betas=list(np.round(out["params"][out["p"]:], 4))))
            print(key, obj, "p", out["p"], round(ev["P_optimal"], 4), round(ev["enrichment"], 1), flush=True)
    save(pd.DataFrame(rows), "e3_xyqaoa_full_datasets")


def scaling(sizes=(4, 5, 6, 7, 8, 9), per=10):
    z = data.zuni()
    rng = np.random.default_rng(SEED + 1)
    rows = []
    for n in sizes:
        sp = perm_space(n)
        for r in range(per if n < 9 else 3):
            sub = z.subset(rng.choice(z.n, n, replace=False))
            Dz = dissim.brainerd_robinson(sub.counts)
            for obj in ("path", "inertia"):
                c = sp.costs(Dz, obj)
                for out in train_xy(sp, c, p_max=3, maxiter=100 if n < 9 else 60, grid=16 if n < 9 else 8):
                    ev = evaluate(sp, c, out["probs"])
                    ev.pop("top_order")
                    rows.append(dict(n=n, instance=r, objective=obj, p=out["p"], qubits=n * n, **ev))
        print("scaling n", n, "done", flush=True)
    save(pd.DataFrame(rows), "e3_xyqaoa_scaling")


def mixer_comparison():
    rows = []
    for key in ["compiegne", "merzbach", "boves", "nelson"]:
        sub, D = prepare(data.load(key))
        chrono = np.argsort(sub.true_rank, kind="stable")
        pick = np.random.default_rng(SEED).permutation(chrono[np.linspace(0, sub.n - 1, 4).round().astype(int)])
        Ds = D[np.ix_(pick, pick)]
        r, trained = gate.run_mixer_comparison(Ds, classical.held_karp(Ds)[1])
        for row in r:
            tape = trained[(row["mixer"], row["p"])]["tape"]
            row["cnots_compiled"] = sum(op.name == "CNOT" for op in gate.compile_native(tape))
            row["cnots_formula"] = gate.cnot_count(4, row["p"], row["mixer"].lower())
            rows.append(dict(dataset=key, **row))
        print(key, "mixers done", flush=True)
    save(pd.DataFrame(rows), "e3_mixer_comparison_n4")


if __name__ == "__main__":
    full_datasets()
    scaling()
    mixer_comparison()
