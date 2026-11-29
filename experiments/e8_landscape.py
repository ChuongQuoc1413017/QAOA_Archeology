"""E8: why does XY-QAOA gain more on the inertia criterion than on path, and why does Grover not?

For every Zuni instance of the E3 scaling study (same seed and draw order; n = 4-9) we compute landscape
statistics of the path, linear and inertia criteria on the swap graph (qseriate.landscape), then relate them to
the measured XY-QAOA (E3) and Grover-mixer (E7) enrichments at depth p = 3.
"""
import numpy as np
import pandas as pd
from common import SEED, data, dissim, save

from qseriate import landscape
from qseriate.subspace import perm_space


def main():
    z = data.zuni()
    rng = np.random.default_rng(SEED + 1)                           # identical draws to E3 / E7 scaling
    rows = []
    for n in (4, 5, 6, 7, 8, 9):
        sp = perm_space(n)
        for r in range(10 if n < 9 else 3):
            D = dissim.brainerd_robinson(z.subset(rng.choice(z.n, n, replace=False)).counts)
            for obj in ("path", "linear", "inertia"):
                rows.append(dict(n=n, instance=r, objective=obj, **landscape.stats(sp, sp.costs(D, obj))))
        print("n", n, "done", flush=True)
    save(pd.DataFrame(rows), "e8_landscape")


if __name__ == "__main__":
    main()
