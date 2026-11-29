"""Landscape statistics of a seriation criterion over all n! orderings, on the swap (Cayley) graph that the
XY mixer moves on: two orderings are neighbours when they differ by exchanging two positions.

Used to explain *why* XY-QAOA does better on some criteria than others (experiment E8):

* ``fdc``            fitness-distance correlation (Jones & Forrest 1995): Pearson r between normalised cost and
                     swap distance to the nearest optimum.  High = a funnel the mixer can follow.
* ``autocorr``       Weinberger (1990) autocorrelation: r between the cost of an ordering and of a random swap
                     neighbour.  High = smooth on the mixer's graph.
* ``local_min_frac`` share of orderings with no improving swap.  Many = rugged.
* ``near_opt_frac``  share of orderings within 5 % of the cost range from the optimum (density of good states;
                     what a structure-blind mixer such as Grover's can exploit).
* ``gap``            (second-best distinct cost - best) / cost range.
"""
from __future__ import annotations

import numpy as np

from .subspace import PermSpace


def swap_distance(space: PermSpace, targets: np.ndarray) -> np.ndarray:
    """Breadth-first search on the swap graph from a set of target orderings (indices into space.perms)."""
    dist = np.full(space.N, -1, dtype=np.int64)
    dist[targets] = 0
    frontier, d = np.asarray(targets), 0
    while frontier.size:
        d += 1
        nb = np.unique(np.concatenate([idx[frontier] for idx in space.partner]))
        nb = nb[dist[nb] < 0]
        dist[nb] = d
        frontier = nb
    return dist


def stats(space: PermSpace, cost: np.ndarray, near: float = 0.05) -> dict:
    c = np.asarray(cost, float)
    cn = (c - c.min()) / (np.ptp(c) or 1.0)
    opt = np.flatnonzero(np.isclose(cn, 0.0, atol=1e-12))
    dist = swap_distance(space, opt)
    nb_min = np.min(np.stack([cn[idx] for idx in space.partner]), axis=0)
    ac = np.mean([np.corrcoef(cn, cn[idx])[0, 1] for idx in space.partner])
    vals = np.unique(np.round(cn, 12))
    return dict(fdc=float(np.corrcoef(cn, dist)[0, 1]), autocorr=float(ac),
                local_min_frac=float(np.mean(cn <= nb_min + 1e-12)),
                near_opt_frac=float(np.mean(cn <= near)),
                gap=float(vals[1]) if len(vals) > 1 else 0.0,
                mean_dist=float(dist.mean()), n_optima=int(len(opt)))


def partial_spearman(x, y, group):
    """Spearman correlation of x and y within groups (ranks centred per group), with a t-test p-value
    (df = N - 2 - (#groups - 1)).  Used to remove the dominant effect of n."""
    import pandas as pd
    from scipy.stats import t as tdist
    df = pd.DataFrame(dict(x=x, y=y, g=group))
    rx = df.groupby("g").x.rank(); ry = df.groupby("g").y.rank()
    rx = rx - rx.groupby(df.g).transform("mean"); ry = ry - ry.groupby(df.g).transform("mean")
    r = float(np.corrcoef(rx, ry)[0, 1])
    dof = len(df) - 2 - (df.g.nunique() - 1)
    tval = r * np.sqrt(dof / max(1e-12, 1 - r * r))
    return r, float(2 * tdist.sf(abs(tval), dof))
