"""E10: mixer design and start state (review follow-up).

On the Zuni scaling instances of E3 (same seed and draw order, n = 4-8, 10 each), both criteria, depth p <= 3:

* mixer  - full swap mixer (all position pairs, C(n,2)^2 exchange gates per layer) vs adjacent swap mixer
           (positions t, t+1 only, (n-1) C(n,2) gates per layer, ~n/2 times shallower); both connect all n!
           orderings (unit test);
* start  - uniform superposition over valid orderings (needs a costly state preparation) vs one valid
           ordering prepared with X gates: the spectral order (classical warm start) or the given row order.
"""
import numpy as np
import pandas as pd
from common import SEED, classical, data, dissim, save

from qseriate.gate import cnot_count
from qseriate.subspace import adjacent_partners, basis_state, evaluate, perm_space, train_xy

STARTS = ("uniform", "spectral", "given")
MIXERS = ("full", "adjacent")


def main():
    z = data.zuni()
    rng = np.random.default_rng(SEED + 1)                           # identical draws to E3 scaling
    rows = []
    for n in (4, 5, 6, 7, 8, 9):
        sp = perm_space(n)
        for r in range(10 if n < 9 else 3):
            D = dissim.brainerd_robinson(z.subset(rng.choice(z.n, n, replace=False)).counts)
            if n == 9:
                continue                                            # draws kept for alignment; n = 9 skipped
            psi = dict(uniform=None, spectral=basis_state(sp, classical.spectral_order(D)),
                       given=basis_state(sp, np.arange(n)))
            parts = dict(full=None, adjacent=adjacent_partners(sp))
            for obj in ("path", "inertia"):
                c = sp.costs(D, obj)
                for mixer in MIXERS:
                    for start in STARTS:
                        for out in train_xy(sp, c, p_max=3, maxiter=80, grid=10, partners=parts[mixer],
                                            psi0=psi[start]):
                            ev = evaluate(sp, c, out["probs"])
                            ev.pop("top_order")
                            rows.append(dict(n=n, instance=r, objective=obj, mixer=mixer, start=start,
                                             p=out["p"], cnots=cnot_count(n, out["p"], "xy" if mixer == "full"
                                                                          else "xy_adj", obj), **ev))
        print("n", n, "done", flush=True)
    save(pd.DataFrame(rows), "e10_mixer_design")


if __name__ == "__main__":
    main()
