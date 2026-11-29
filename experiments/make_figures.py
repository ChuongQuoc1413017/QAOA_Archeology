"""Journal-style figures (Figs 2-5) from results/*.csv.

Usage:  python experiments/make_figures.py          # writes figures/fig*.pdf (vector) and fig*.png (600 dpi)
The notebook imports the same functions, so the paper and the notebook always show identical figures.

Style: sized for a 180 mm double-column width; 7-8 pt Arial; legends sit outside the plotting area;
panels are lettered (a), (b), ...; colours come from a fixed, colour-blind-checked categorical palette and every
method also has its own marker, so the figures still read in greyscale.
"""
from math import factorial
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parent.parent
import sys  # noqa: E402
sys.path.insert(0, str(ROOT))
RES, FIG = ROOT / "results", ROOT / "figures"
MM = 1 / 25.4
FULL, HALF = 180 * MM, 88 * MM

STYLE = {
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 7.5, "axes.labelsize": 7.5, "axes.titlesize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "legend.fontsize": 7, "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.minor.width": 0.4, "ytick.minor.width": 0.4, "xtick.major.size": 3, "ytick.major.size": 3,
    "xtick.minor.size": 1.8, "ytick.minor.size": 1.8, "xtick.direction": "out", "ytick.direction": "out",
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False,
    "lines.linewidth": 1.2, "lines.markersize": 4, "errorbar.capsize": 1.8,
    "legend.frameon": False, "legend.handlelength": 2.2, "legend.columnspacing": 1.4, "legend.handletextpad": 0.5,
    "savefig.dpi": 600, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
    "pdf.fonttype": 42, "ps.fonttype": 42, "mathtext.default": "regular",
}

PAL = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
GREY = "#7f7f7f"
# method -> (colour, marker, linestyle); colour is fixed per method across every figure
M = {
    "CA":                       (PAL[0], "o", "-"),
    "Spectral":                 (PAL[1], "s", "-"),
    "OLO":                      (PAL[2], "D", "-"),
    "Path optimum":             (PAL[3], "v", "-"),
    "Linear optimum":           (PAL[4], "^", "-"),
    "Inertia optimum":          (PAL[5], "o", "-"),
    "Q-LNS (XY-QAOA, inertia)": (PAL[5], "s", "--"),
    "LNS (random, inertia)":    (GREY,   "^", ":"),
    "QUBO + SA (path)":         (PAL[7], "v", "-"),
    "QUBO + SA (inertia)":      (PAL[6], "o", "-"),
}
LABEL = {"Q-LNS (XY-QAOA, inertia)": "Q-LNS, XY-QAOA windows (inertia)",
         "LNS (random, inertia)": "LNS, random windows (inertia)",
         "QUBO + SA (path)": "QUBO + SA (path)", "QUBO + SA (inertia)": "QUBO + SA (inertia)",
         "OLO": "Optimal leaf ordering", "CA": "Correspondence analysis", "Spectral": "Spectral"}
NAME = {"compiegne": "Compiègne", "merzbach": "Merzbach", "boves": "Boves", "nelson": "Nelson",
        "zuni": "Zuni", "bornholm": "Bornholm", "munsingen": "Münsingen", "mississippi": "Mississippi",
        "farah": "Tell el-Far'ah"}
TAU = r"|Kendall $\tau_b$|"


def lab(m):
    return LABEL.get(m, m)


def panel(ax, letter, x=-0.13, y=1.04):
    ax.text(x, y, f"({letter})", transform=ax.transAxes, fontsize=8.5, fontweight="bold", va="bottom", ha="left")


def handle(m, **kw):
    c, mk, ls = M[m]
    return Line2D([], [], color=c, marker=mk, ls=ls, mfc=c if ls != "--" else "white", mec=c, label=lab(m), **kw)


def save(fig, name):
    FIG.mkdir(exist_ok=True)
    with mpl.rc_context(STYLE):                    # text is laid out at draw time, so save inside the style too
        for ext in ("pdf", "png"):
            fig.savefig(FIG / f"{name}.{ext}")
    return fig


# --------------------------------------------------------------------------------------------- Fig 2
def fig2_bootstrap(bt=None):
    bt = pd.read_csv(RES / "e1_bootstrap.csv") if bt is None else bt
    order = ["CA", "Spectral", "OLO", "Path optimum", "Inertia optimum"]
    dsets = [d for d in ["compiegne", "merzbach", "boves", "nelson", "zuni", "bornholm"] if d in set(bt.dataset)]
    with mpl.rc_context(STYLE):
        fig, ax = plt.subplots(figsize=(FULL, 62 * MM))
        w = 0.14
        for k, m in enumerate(order):
            c, mk, _ = M[m]
            g = bt[bt.method == m].groupby("dataset").abs_tau_b
            mean, lo, hi = (g.mean().reindex(dsets), g.quantile(.025).reindex(dsets), g.quantile(.975).reindex(dsets))
            x = np.arange(len(dsets)) + (k - (len(order) - 1) / 2) * w
            ax.errorbar(x, mean, yerr=[(mean - lo).clip(lower=0), (hi - mean).clip(lower=0)], fmt=mk, color=c,
                        mfc=c, mec="white", mew=0.4, ms=4.5, elinewidth=0.9, label=lab(m))
        for i in range(1, len(dsets)):
            ax.axvline(i - 0.5, color="#d9d9d9", lw=0.5, zorder=0)
        ax.set_xticks(range(len(dsets)), [NAME[d] for d in dsets])
        ax.tick_params(axis="x", length=0)
        ax.set_xlim(-0.5, len(dsets) - 0.5)
        ax.set_ylim(0, 1.04)
        ax.set_ylabel(f"{TAU} with true order\n(mean and 95% bootstrap interval)")
        hs = [Line2D([], [], ls="none", marker=M[m][1], color=M[m][0], mec="white", mew=0.4, ms=5, label=lab(m))
              for m in order]
        ax.legend(handles=hs, ncol=5, loc="lower center", bbox_to_anchor=(0.5, 1.01), borderaxespad=0.3)
        fig.tight_layout()
    return save(fig, "fig2_bootstrap")


# --------------------------------------------------------------------------------------------- Fig 3
def fig3_zuni(e2=None):
    e2 = pd.read_csv(RES / "e2_zuni_instances.csv") if e2 is None else e2
    sizes = sorted(e2.n.unique())
    # Linear optimum is omitted from (a): it lies within 0.005 of the inertia optimum at every n (see the notebook table)
    acc = ["CA", "Spectral", "OLO", "Path optimum", "Inertia optimum", "Q-LNS (XY-QAOA, inertia)"]
    gap = [("QUBO + SA (path)", "path_gap_pct"), ("QUBO + SA (inertia)", "inertia_gap_pct"),
           ("LNS (random, inertia)", "inertia_gap_pct"), ("Q-LNS (XY-QAOA, inertia)", "inertia_gap_pct")]
    with mpl.rc_context(STYLE):
        fig, (a, b) = plt.subplots(1, 2, figsize=(FULL, 78 * MM), gridspec_kw=dict(width_ratios=[1.35, 1]))
        w = 0.42
        for j, m in enumerate(acc):
            c, mk, ls = M[m]
            g = e2[e2.method == m].groupby("n").abs_tau_b
            mu, se = g.mean(), g.sem()
            x = mu.index + (j - (len(acc) - 1) / 2) * w
            a.errorbar(x, mu, yerr=1.96 * se, fmt=mk + ls, color=c, mfc=c if ls != "--" else "white", mec=c,
                       ms=4, elinewidth=0.8, lw=1.0)
        a.set_xticks(sizes)
        a.set_xlim(sizes[0] - 2, sizes[-1] + 2)
        a.set_xlabel(r"Assemblages per sub-problem, $n$")
        a.set_ylabel(f"{TAU} with mean ceramic date\n(mean ± 95% CI, 50 sub-problems per $n$)")
        panel(a, "a")
        for m, col in gap:
            c, mk, ls = M[m]
            g = e2[e2.method == m].groupby("n")[col].mean()
            b.plot(g.index, g, marker=mk, ls=ls, color=c, mfc=c if ls != "--" else "white", mec=c, lw=1.0, ms=4)
        b.set_yscale("symlog", linthresh=0.01, linscale=0.6)
        b.set_ylim(-0.002, 40)
        b.set_yticks([0, 0.01, 0.1, 1, 10], ["0", "0.01", "0.1", "1", "10"])
        b.set_xticks(sizes)
        b.set_xlim(sizes[0] - 1, sizes[-1] + 1)
        b.set_xlabel(r"Assemblages per sub-problem, $n$")
        b.set_ylabel("Mean gap to the optimum of its\nown criterion (%, symmetric log)")
        panel(b, "b")
        names = acc[:5] + ["Q-LNS (XY-QAOA, inertia)", "LNS (random, inertia)", "QUBO + SA (path)", "QUBO + SA (inertia)"]
        fig.legend(handles=[handle(m, ms=4) for m in names], ncol=5, loc="lower center",
                   bbox_to_anchor=(0.5, 1.0), borderaxespad=0.2)
        fig.tight_layout(w_pad=2.5)
    return save(fig, "fig3_zuni_instances")


# --------------------------------------------------------------------------------------------- Fig 4
def fig4_scaling(sc=None):
    sc = pd.read_csv(RES / "e3_xyqaoa_scaling.csv") if sc is None else sc
    depth_col = {1: "#9ecae9", 2: "#4a90d9", 3: "#08306b"}          # one hue, light -> dark = shallow -> deep
    with mpl.rc_context(STYLE):
        fig, axes = plt.subplots(1, 2, figsize=(FULL, 68 * MM), sharey=True)
        nn = np.arange(sc.n.min(), sc.n.max() + 1)
        for ax, obj, letter in zip(axes, ["path", "inertia"], "ab"):
            for p, g in sc[sc.objective == obj].groupby("p"):
                s_ = g.groupby("n").P_optimal
                med = s_.median()
                ax.errorbar(med.index, med, yerr=[(med - s_.quantile(.25)).clip(lower=0),
                                                   (s_.quantile(.75) - med).clip(lower=0)],
                            fmt="o-", color=depth_col[p], ms=3.5, elinewidth=0.8, lw=1.1)
            ax.plot(nn, [2 / factorial(int(v)) for v in nn], ls=(0, (2, 2)), color=GREY, lw=1.0)
            ax.set_yscale("log")
            ax.set_xticks(nn)
            ax.set_xlabel(r"Assemblages, $n$  (qubits = $n^2$)")
            ax.set_title(rf"$\bf{{({letter})}}$   {obj.capitalize()} criterion", loc="left", pad=6)
        axes[0].set_ylabel("P(optimal ordering)\n(median and IQR over Zuni sub-problems)")
        hs = [Line2D([], [], color=depth_col[p], marker="o", ms=3.5, label=f"XY-QAOA, depth $p$ = {p}") for p in (1, 2, 3)]
        hs.append(Line2D([], [], color=GREY, ls=(0, (2, 2)), label=r"Random valid ordering, $2/n!$"))
        fig.legend(handles=hs, ncol=4, loc="lower center", bbox_to_anchor=(0.5, 1.0), borderaxespad=0.2)
        fig.tight_layout(w_pad=1.5)
    return save(fig, "fig4_xyqaoa_scaling")


# --------------------------------------------------------------------------------------------- Fig 5
def fig5_noise(nz=None):
    nz = pd.read_csv(RES / "e4_noise_trajectories_n4.csv") if nz is None else nz
    p2s = sorted(nz.p2.unique())
    xpos = {v: i for i, v in enumerate(p2s)}                       # categorical x: 0 is a real level, not log(0)
    xt = [f"{v * 1e4:g}" for v in p2s]                           # 0, 1, 3, 10, 30 (x 10^-4)
    shade = {("XY", 1): "#9ecae9", ("XY", 2): "#4a90d9", ("XY", 3): "#08306b",
             ("X", 1): "#fdbe85", ("X", 2): "#f2793a", ("X", 3): "#a63603"}
    cols = [("P_valid", "P_valid_se", "P(valid ordering)"), ("P_optimal", "P_optimal_se", "P(optimal), raw"),
            ("P_optimal_given_valid", None, "P(optimal | valid)")]
    with mpl.rc_context(STYLE):
        fig, axes = plt.subplots(2, 3, figsize=(FULL, 105 * MM), sharex=True)
        dsets = list(dict.fromkeys(nz.dataset))
        for r, name in enumerate(dsets):
            gd = nz[nz.dataset == name]
            for (mixer, p), g in gd.groupby(["mixer", "p"]):
                g = g.sort_values("p2")
                x = g.p2.map(xpos)
                st = dict(color=shade[(mixer, p)], marker="o" if mixer == "XY" else "s", ms=3,
                          ls="-" if mixer == "XY" else "--", lw=1.0, elinewidth=0.7)
                for c, (v, se, _) in enumerate(cols):
                    axes[r, c].errorbar(x, g[v], yerr=g[se] if se else None, **st)
            for c in (1, 2):
                axes[r, c].axhline(2 / 24, color=GREY, ls=(0, (2, 2)), lw=0.9, zorder=0)
            axes[r, 0].annotate(NAME.get(name, name), xy=(-0.42, 0.5), xycoords="axes fraction", rotation=90,
                                va="center", ha="center", fontsize=8, fontweight="bold")
        for c, (_, _, ylab) in enumerate(cols):
            axes[0, c].set_title(ylab, pad=4)
            for r in range(2):
                axes[r, c].set_ylim(bottom=0)
                axes[r, c].set_xticks(range(len(p2s)), xt)
                axes[r, c].set_xlim(-0.3, len(p2s) - 0.7)
            axes[1, c].set_xlabel(r"Two-qubit error rate $p_2$ ($\times 10^{-4}$)")
        for r in range(2):
            axes[r, 0].set_ylabel("Probability")
        for k, ax in enumerate(axes.flat):
            panel(ax, "abcdef"[k], x=-0.2)
        hs = [Line2D([], [], color=shade[("XY", p)], marker="o", ms=3, label=f"XY mixer, $p$ = {p}") for p in (1, 2, 3)]
        hs += [Line2D([], [], color=shade[("X", p)], marker="s", ms=3, ls="--", label=f"X mixer, $p$ = {p}") for p in (1, 2, 3)]
        hs.append(Line2D([], [], color=GREY, ls=(0, (2, 2)), label=r"Random valid ordering, $2/4!$"))
        fig.legend(handles=hs, ncol=7, loc="lower center", bbox_to_anchor=(0.5, 1.0), borderaxespad=0.2,
                   columnspacing=1.0, handlelength=2.0)
        fig.tight_layout(h_pad=1.2, w_pad=1.8)
        fig.subplots_adjust(left=0.1)
    return save(fig, "fig5_noise")


# --------------------------------------------------------------------------------------------- Fig 6
SOLVER = {  # solver -> (label, colour, marker, linestyle)
    "exact":          ("Exact enumeration (720 queries/window)", "#4d4d4d", "x", ":"),
    "qaoa":           ("XY-QAOA, trained per window", PAL[5], "o", "-"),
    "random_matched": ("Random, same budget as trained QAOA", GREY, "^", "-"),
    "qaoa_fixed":     ("XY-QAOA, transferred angles (32 shots)", PAL[5], "s", "--"),
    "local":          ("Classical local search (32 queries)", PAL[0], "D", "--"),
    "random":         ("Random sampling (32 shots)", GREY, "v", "--"),
}


def fig6_fair_qlns(e6=None):
    e6 = pd.read_csv(RES / "e6_fair_qlns_zuni.csv") if e6 is None else e6
    sizes = sorted(e6.n.unique())
    with mpl.rc_context(STYLE):
        fig, axes = plt.subplots(1, 2, figsize=(FULL, 70 * MM), sharey=True)
        for ax, start, letter in zip(axes, ["spectral", "random"], "ab"):
            g = e6[e6.start == start]
            for sv, (label, c, mk, ls) in SOLVER.items():
                h = g[g.solver == sv]
                if h.empty:
                    continue
                share = h.groupby("n").at_best.mean() * 100
                ax.plot(share.index, share, marker=mk, ls=ls, color=c, mfc=c if ls != "--" else "white", mec=c,
                        lw=1.1, ms=4)
            ax.set_xticks(sizes)
            ax.set_xlim(sizes[0] - 1, sizes[-1] + 1)
            ax.set_ylim(-3, 103)
            ax.set_xlabel(r"Assemblages per sub-problem, $n$")
            ax.set_title(rf"$\bf{{({letter})}}$   Start: {'spectral order' if start == 'spectral' else 'random order'}",
                         loc="left", pad=6)
        axes[0].set_ylabel("Sub-problems where Q-LNS reaches\nthe best inertia value (%)")
        hs = [Line2D([], [], color=c, marker=mk, ls=ls, mfc=c if ls != "--" else "white", mec=c, ms=4, label=label)
              for sv, (label, c, mk, ls) in SOLVER.items() if sv in set(e6.solver)]
        fig.legend(handles=hs, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1.0), borderaxespad=0.2)
        fig.tight_layout(w_pad=1.5)
    return save(fig, "fig6_fair_qlns")


# --------------------------------------------------------------------------------------------- Fig 7
def fig7_baselines(w=None, gx=None, sc=None):
    w = pd.read_csv(RES / "e7_window_baselines.csv") if w is None else w
    gx = pd.read_csv(RES / "e7_grover_vs_xy.csv") if gx is None else gx
    sc = pd.read_csv(RES / "e3_xyqaoa_scaling.csv") if sc is None else sc
    with mpl.rc_context(STYLE):
        fig, (a, b) = plt.subplots(1, 2, figsize=(FULL, 72 * MM), gridspec_kw=dict(width_ratios=[1.15, 1]))
        g = w[w.start == "random"]
        cl = {"local": ("Stochastic local search", PAL[0], "D"), "sa": ("Simulated annealing", PAL[6], "o"),
              "steepest": ("Steepest descent", PAL[1], "s")}
        for sv, (label, c, mk) in cl.items():
            s_ = g[g.solver == sv].groupby("budget").at_best.mean() * 100
            a.plot(s_.index, s_, marker=mk, color=c, lw=1.1, ms=4, label=f"{label} (classical)")
        refs = [("qaoa_fixed", "XY-QAOA, 32 shots", PAL[5], "-"), ("grover_fixed", "Grover-mixer QAOA, 32 shots", PAL[3], "-."),
                ("exact", "Exact enumeration, 720 queries", "#4d4d4d", ":"), ("random", "Random sampling, 32 queries", GREY, "--")]
        for sv, label, c, ls in refs:
            v = g[g.solver == sv].at_best.mean() * 100
            a.axhline(v, color=c, ls=ls, lw=1.4 if sv == "qaoa_fixed" else 1.1, label=label, zorder=1)
        a.set_xscale("log", base=2)
        bud = sorted(g[g.solver == "local"].budget.unique())
        a.set_xticks(bud, [str(int(x)) for x in bud])
        a.set_xlabel("Classical queries per window")
        a.set_ylabel("Sub-problems reaching the best\ninertia value from a random start (%)")
        a.set_ylim(0, 100)
        a.set_title(r"$\bf{(a)}$   Window solvers, 200 Zuni sub-problems", loc="left", pad=6)
        gs = gx[gx.part == "scaling"]
        sty = {("XY", "inertia"): (PAL[5], "o", "-"), ("XY", "path"): (PAL[5], "o", "--"),
               ("Grover", "inertia"): (PAL[3], "s", "-"), ("Grover", "path"): (PAL[3], "s", "--")}
        for (mix, obj), (c, mk, ls) in sty.items():
            d = sc if mix == "XY" else gs
            m = d[(d.objective == obj) & (d.p == 3)].groupby("n").enrichment.median()
            b.plot(m.index, m, marker=mk, ls=ls, color=c, mfc=c if ls == "-" else "white", mec=c, lw=1.1, ms=4,
                   label=f"{mix} mixer, {obj}")
        b.axhline(1, color=GREY, ls=":", lw=0.9)
        b.set_yscale("log")
        b.set_xlabel(r"Assemblages, $n$")
        b.set_ylabel("Enrichment over random valid ordering\n(median, depth $p$ = 3)")
        b.set_title(r"$\bf{(b)}$   Grover vs XY mixer, whole problems", loc="left", pad=6)
        b.legend(loc="upper left", frameon=False)
        h1, l1 = a.get_legend_handles_labels()
        fig.legend(h1, l1, ncol=4, loc="lower center", bbox_to_anchor=(0.5, 1.0), borderaxespad=0.2)
        fig.tight_layout(w_pad=2.0)
    return save(fig, "fig7_baselines")


# --------------------------------------------------------------------------------------------- Fig 8
def landscape_table():
    from qseriate.landscape import partial_spearman
    L = pd.read_csv(RES / "e8_landscape.csv")
    xy = pd.read_csv(RES / "e3_xyqaoa_scaling.csv")
    gr = pd.read_csv(RES / "e7_grover_vs_xy.csv")
    gr = gr[gr.part == "scaling"]
    key = ["n", "instance", "objective"]
    m = (L.merge(xy[xy.p == 3][key + ["enrichment"]].rename(columns={"enrichment": "xy"}), on=key)
          .merge(gr[gr.p == 3][key + ["enrichment"]].rename(columns={"enrichment": "grover"}), on=key))
    rows = []
    for metric, label in [("fdc", "Fitness–distance\ncorrelation"), ("autocorr", "Swap\nautocorrelation"),
                          ("local_min_frac", "Share of\nlocal minima"), ("near_opt_frac", "Share of near-\noptimal orderings")]:
        for mix in ("xy", "grover"):
            r, p = partial_spearman(m[metric], np.log10(m[mix]), m.n)
            rows.append(dict(metric=metric, label=label, mixer=mix, r=r, p=p, N=len(m)))
    return L, m, pd.DataFrame(rows)


def fig8_landscape():
    L, m, T = landscape_table()
    crit = {"path": (PAL[3], "v", "--"), "linear": (PAL[4], "^", ":"), "inertia": (PAL[5], "o", "-")}
    with mpl.rc_context(STYLE):
        fig, axes = plt.subplots(1, 3, figsize=(FULL, 64 * MM), gridspec_kw=dict(width_ratios=[1, 1, 1.05]))
        for obj, (c, mk, ls) in crit.items():
            g = L[L.objective == obj].groupby("n")
            axes[0].plot(g.autocorr.median().index, g.autocorr.median(), marker=mk, ls=ls, color=c, ms=3.5, lw=1.1,
                         label=obj.capitalize())
            lm = g.local_min_frac.median() * 100
            axes[1].plot(lm.index, lm, marker=mk, ls=ls, color=c, ms=3.5, lw=1.1)
        axes[0].set_ylabel("Cost autocorrelation between\nswap neighbours (median)")
        axes[1].set_yscale("log")
        axes[1].set_ylabel("Orderings that are swap\nlocal minima (%, median)")
        for ax, letter in zip(axes[:2], "ab"):
            ax.set_xlabel(r"Assemblages, $n$")
            ax.set_xticks(range(4, 10))
            ax.set_title(rf"$\bf{{({letter})}}$", loc="left", pad=6)
        axes[0].legend(title="Criterion", loc="lower right", title_fontsize=7)
        ax = axes[2]
        labels = list(dict.fromkeys(T.label))
        y = np.arange(len(labels))
        for k, (mix, c, name) in enumerate([("xy", PAL[5], "XY mixer"), ("grover", PAL[3], "Grover mixer")]):
            t = T[T.mixer == mix].set_index("label").reindex(labels)
            ax.barh(y + (-0.2 if k == 0 else 0.2), t.r, height=0.36, color=c, label=name)
            for yy, (r, p) in zip(y + (-0.2 if k == 0 else 0.2), zip(t.r, t.p)):
                star = "***" if p < 0.001 else "**" if p < 0.01 else "*" if p < 0.05 else ""
                if star:
                    ax.text(r + (0.01 if r >= 0 else -0.01), yy, star, va="center", ha="left" if r >= 0 else "right",
                            fontsize=7)
        ax.axvline(0, color="#333333", lw=0.6)
        ax.set_yticks(y, labels)
        ax.invert_yaxis()
        ax.set_xlim(-0.45, 0.45)
        ax.set_xlabel("Partial Spearman $r$\n(log enrichment, within $n$, $p$ = 3)")
        ax.set_title(r"$\bf{(c)}$", loc="left", pad=6)
        ax.legend(loc="upper left", handlelength=1.2)
        fig.tight_layout(w_pad=1.2)
    return save(fig, "fig8_landscape")


# --------------------------------------------------------------------------------------------- Fig 9
def fig9_tts(t=None, sc=None):
    t = pd.read_csv(RES / "e12_classical_tts.csv") if t is None else t
    sc = pd.read_csv(RES / "e3_xyqaoa_scaling.csv") if sc is None else sc
    q = (sc.groupby(["n", "instance", "objective"]).shots_for_99pct.min().reset_index()
           .rename(columns={"shots_for_99pct": "tts99"}).assign(solver="qaoa"))
    a = pd.concat([t, q])
    sty = {"qaoa": ("XY-QAOA, ideal (training and state preparation excluded)", PAL[5], "o", "-"),
           "tabu": ("Tabu search", PAL[1], "s", "--"), "sa": ("Simulated annealing", PAL[6], "D", "--"),
           "pt": ("Parallel tempering", PAL[0], "^", "--"), "random": ("Random sampling", GREY, "v", ":")}
    with mpl.rc_context(STYLE):
        fig, axes = plt.subplots(1, 2, figsize=(FULL, 68 * MM), sharey=True)
        for ax, obj, letter in zip(axes, ["path", "inertia"], "ab"):
            g = a[a.objective == obj]
            for sv, (label, c, mk, ls) in sty.items():
                h = g[g.solver == sv].groupby("n").tts99
                med = h.median()
                ax.errorbar(med.index, med, yerr=[(med - h.quantile(.25)).clip(lower=0), (h.quantile(.75) - med).clip(lower=0)],
                            fmt=mk, ls=ls, color=c, mfc=c if ls == "-" else "white", mec=c, ms=4, lw=1.1, elinewidth=0.7,
                            label=label)
            ax.set_yscale("log")
            ax.set_xticks(range(4, 10))
            ax.set_xlabel(r"Assemblages, $n$")
            ax.set_title(rf"$\bf{{({letter})}}$   {obj.capitalize()} criterion", loc="left", pad=6)
        axes[0].set_ylabel("Cost queries (shots) for 99% chance\nof finding the optimum (median, IQR)")
        h, l = axes[0].get_legend_handles_labels()
        fig.legend(h, l, ncol=3, loc="lower center", bbox_to_anchor=(0.5, 1.0), borderaxespad=0.2)
        fig.tight_layout(w_pad=1.5)
    return save(fig, "fig9_tts")


def main():
    for f in (fig2_bootstrap, fig3_zuni, fig4_scaling, fig5_noise, fig6_fair_qlns, fig7_baselines, fig8_landscape, fig9_tts):
        plt.close(f())
        print("wrote", f.__name__)


if __name__ == "__main__":
    main()
