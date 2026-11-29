"""Agreement between a seriation and a known chronology, and the statistics used across instances."""
import numpy as np
import pandas as pd
from scipy.stats import friedmanchisquare, kendalltau, spearmanr, wilcoxon


def agreement(order, true_rank) -> dict:
    """|Kendall tau-b| and |Spearman rho| between positions and the true chronology (direction-free)."""
    pos = np.argsort(np.asarray(order))
    tr = np.asarray(true_rank, float)
    return dict(abs_tau_b=abs(kendalltau(pos, tr).statistic), abs_rho=abs(spearmanr(pos, tr).statistic))


def bootstrap_ci(x, B=2000, alpha=0.05, seed=0):
    x = np.asarray(x, float)
    rng = np.random.default_rng(seed)
    means = rng.choice(x, size=(B, len(x))).mean(1)
    return float(x.mean()), float(np.quantile(means, alpha / 2)), float(np.quantile(means, 1 - alpha / 2))


def holm(pvals):
    p = np.asarray(pvals, float)
    order = np.argsort(p)
    adj = np.empty_like(p)
    running = 0.0
    for r, i in enumerate(order):
        running = max(running, (len(p) - r) * p[i])
        adj[i] = min(1.0, running)
    return adj


def compare_methods(df: pd.DataFrame, value: str, method_col="method", block_col="instance", reference=None):
    """Friedman test across methods + Holm-corrected Wilcoxon signed-rank tests against `reference`.

    Effect size = matched-pairs rank-biserial correlation (positive = method beats the reference)."""
    wide = df.pivot_table(index=block_col, columns=method_col, values=value).dropna()
    stat, p = friedmanchisquare(*[wide[c] for c in wide.columns])
    rows = []
    ref = reference or wide.columns[0]
    for m in wide.columns:
        if m == ref:
            continue
        d = wide[m] - wide[ref]
        nz = d[d != 0]
        if len(nz) == 0:
            rows.append(dict(method=m, median_diff=0.0, wins=0, ties=len(d), losses=0, p=1.0, rank_biserial=0.0))
            continue
        w = wilcoxon(nz)
        r = np.argsort(np.argsort(np.abs(nz))) + 1
        rb = (r[nz > 0].sum() - r[nz < 0].sum()) / r.sum()
        rows.append(dict(method=m, median_diff=float(d.median()), wins=int((d > 0).sum()), ties=int((d == 0).sum()),
                         losses=int((d < 0).sum()), p=float(w.pvalue), rank_biserial=float(rb)))
    out = pd.DataFrame(rows)
    out["p_holm"] = holm(out.p)
    return dict(friedman_chi2=float(stat), friedman_p=float(p), n_blocks=len(wide), reference=ref), out
