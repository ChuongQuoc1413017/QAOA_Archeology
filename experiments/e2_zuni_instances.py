"""E2: 200 random Zuni sub-problems (n = 8, 12, 16, 20; 50 each), scored against mean ceramic dates.

Gives the statistical power for RQ1 (Friedman + Holm-corrected Wilcoxon) and RQ4 (does Q-LNS reach the
exact optimum?).  For n = 8 the full XY-QAOA is also simulated exactly (64-qubit circuit equivalent).
"""
import numpy as np
import pandas as pd
from common import SEED, agreement, classical_suite, data, dissim, save, score_rows

from qseriate.subspace import evaluate, perm_space, train_xy

SIZES = (8, 12, 16, 20)
PER_SIZE = 50


def main():
    z = data.zuni()
    rng = np.random.default_rng(SEED)
    rows, qrows = [], []
    for n in SIZES:
        for r in range(PER_SIZE):
            idx = rng.choice(z.n, n, replace=False)
            sub = z.subset(idx)
            D = dissim.brainerd_robinson(sub.counts)
            res = classical_suite(sub, D, sa_reads=64, sa_sweeps=1000, seed=r)
            inst = f"n{n}-{r:02d}"
            rows += score_rows(sub, D, res, extra=dict(instance=inst, n=n))
            if n == 8:
                sp = perm_space(8)
                for obj in ("path", "inertia"):
                    c = sp.costs(D, obj)
                    for out in train_xy(sp, c, p_max=3, maxiter=100):
                        ev = evaluate(sp, c, out["probs"])
                        top = ev.pop("top_order")
                        qrows.append(dict(instance=inst, n=n, objective=obj, p=out["p"], **ev,
                                          top_order_abs_tau_b=agreement(top, sub.true_rank)["abs_tau_b"]))
        print("size", n, "done", flush=True)
    save(pd.DataFrame(rows), "e2_zuni_instances")
    save(pd.DataFrame(qrows), "e2_zuni_xyqaoa_n8")


if __name__ == "__main__":
    main()
