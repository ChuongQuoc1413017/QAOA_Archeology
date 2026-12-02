"""Regenerate the manuscript figures from the case-study result tables.

Writes overleaf/figures/Fig1.pdf (Cases 1-3), Fig2.pdf (usefulness matrix) and Fig3.pdf (flowchart), sized for the
174 mm JAMT text width with 8 pt lettering (journal artwork guidelines).
Colour code used throughout: blue = classical, orange = quantum (colour-blind-safe pair);
marker shape and direct labels carry identity as well, so the figures also read in greyscale.
Run from this folder:  python make_figures.py
"""
import os
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "overleaf" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

CLASSICAL = "#257de0"   # blue
QUANTUM = "#f47230"     # orange
INK = "#191919"
INK2 = "#666666"
GRID = "#e6e6e6"
NEUTRAL = "#d9d9d9"

mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
    "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.6,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "lines.linewidth": 1.3,
    "pdf.fonttype": 42, "savefig.bbox": "tight", "savefig.pad_inches": 0.02,
})

SEC_H, SEC_YR, AGE_UNIV = 3600.0, 3.156e7, 4.35e17


def _preview(fig, name):
    d = os.environ.get("PREVIEW_DIR")
    if d:
        fig.savefig(Path(d) / f"{name}.png", dpi=200)


def panel_label(ax, s, x=-0.02):
    ax.text(x, 1.04, s, transform=ax.transAxes, fontsize=10, fontweight="bold", ha="right", va="bottom")


# ----------------------------------------------------------------------------- Case 1
def case1(axes):
    sweep = pd.read_csv(ROOT / "case1_resource_estimate/results/resource_sweep.csv")
    meas = pd.read_csv(ROOT / "case1_resource_estimate/results/classical_timings.csv")
    data = pd.read_csv(ROOT / "case1_resource_estimate/results/dataset_table.csv")
    names = {"path": "Path (Held–Karp DP)", "linear": "Linear (subset DP)",
             "inertia": "Inertia (enumeration)"}
    for i, (ax, obj) in enumerate(zip(axes, ["path", "linear", "inertia"])):
        s = sweep[sweep.objective == obj].sort_values("n")
        ax.fill_between(s.n, s.quantum_s_1us, s.quantum_s_100us, color=QUANTUM, alpha=0.18, lw=0)
        ax.plot(s.n, s.quantum_s_10us, color=QUANTUM)
        ax.plot(s.n, s.classical_exact_s, color=CLASSICAL, ls=(0, (4, 2)))
        m = meas[meas.objective == obj]
        ax.plot(m.n, m.seconds, "o", ms=3.2, color=CLASSICAL, mec="white", mew=0.5, zorder=4)
        if obj == "inertia":
            h = data[data.objective == "inertia"]
            ax.plot(h.n, h.heuristic_best_known_s, "x", ms=4.5, mew=1.2, color=INK, zorder=5)
            # crossover at 10 us / Toffoli
            diff = s.classical_exact_s.values - s.quantum_s_10us.values
            k = np.argmax(diff > 0)
            ax.annotate(f"crossover\nn = {int(s.n.values[k])}", xy=(s.n.values[k], s.quantum_s_10us.values[k]),
                        xytext=(30, 1e-3), fontsize=8, color=INK, ha="left",
                        arrowprops=dict(arrowstyle="-", color=INK2, lw=0.6))
        for y, lab in ((1, "1 s"), (SEC_H, "1 h"), (SEC_YR, "1 yr"), (AGE_UNIV, "age of\nuniverse")):
            ax.axhline(y, color=GRID, lw=0.7, zorder=0)
            if i == 2:
                ax.text(81, y, lab, fontsize=8, color=INK2, va="center", ha="left", clip_on=False)
        ax.set_yscale("log"); ax.set_ylim(1e-6, 1e20); ax.set_xlim(4, 80)
        ax.set_yticks([1e-6, 1e-2, 1e2, 1e6, 1e10, 1e14, 1e18])
        ax.set_title(names[obj], loc="left", color=INK)
        ax.set_xlabel("assemblages $n$")
        if i == 0:
            ax.set_ylabel("time to optimum (s)")
        else:
            ax.tick_params(labelleft=False)
    panel_label(axes[0], "a", x=-0.3)
    handles = [
        (Line2D([], [], color=QUANTUM), Patch(color=QUANTUM, alpha=0.18)),
        Line2D([], [], color=CLASSICAL, ls=(0, (4, 2)), marker="o", ms=3.2, mec="white"),
        Line2D([], [], color=INK, ls="", marker="x", ms=4.5, mew=1.2),
    ]
    from matplotlib.legend_handler import HandlerTuple
    axes[1].legend(handles, ["Grover search, fault-tolerant (10 µs; band 1–100 µs per Toffoli)",
                             "exact classical solver, 1 core (dots measured)",
                             "classical heuristic to best-known value (9 datasets)"],
                   handler_map={tuple: HandlerTuple(ndivide=None, pad=0)}, loc="lower center",
                   bbox_to_anchor=(0.35, 1.2), ncol=1, frameon=False, handlelength=2.6, labelspacing=0.25)


# ----------------------------------------------------------------------------- Case 2
def case2(ax_det, ax_qpe):
    r = pd.read_csv(ROOT / "case2_chemistry/results/resource_estimate.csv")
    mols = [("CuCl", "CuCl", "o", "full"), ("CuCl4^2-", r"[CuCl$_4$]$^{2-}$", "s", "none")]
    exact_max = 9.1e11
    ax_det.axhspan(exact_max, 1e30, color=GRID, alpha=0.6, lw=0, zorder=0)
    ax_det.axhline(exact_max, color=INK2, lw=0.8, ls=(0, (3, 2)))
    ax_det.text(9, 3e28, "beyond largest exact CI\n(9.1 × 10$^{11}$ dets)",
                fontsize=8, color=INK2, va="top")
    for key, lab, mk, fill in mols:
        d = r[r.system == key].sort_values("n_orbitals")
        ax_det.plot(d.n_orbitals, d.determinants, marker=mk, ms=4, color=CLASSICAL, mfc=CLASSICAL if fill == "full" else "white",
                    label=lab, lw=1.3)
        ax_qpe.fill_between(d.n_orbitals, d.qpe_days_tau1us, d.qpe_days_tau100us, color=QUANTUM, alpha=0.13, lw=0)
        ax_qpe.plot(d.n_orbitals, d.qpe_days_tau10us, marker=mk, ms=4, color=QUANTUM,
                    mfc=QUANTUM if fill == "full" else "white", label=lab, lw=1.3)
    ax_det.set_yscale("log"); ax_det.set_ylim(1, 1e30); ax_det.set_yticks([1e0, 1e6, 1e12, 1e18, 1e24, 1e30])
    ax_det.set_xlabel("active orbitals"); ax_det.set_ylabel("determinants (exact CI)")
    ax_det.set_title("Exact classical CI", loc="left")
    ax_det.legend(loc="lower right", frameon=False, borderaxespad=0.2)
    for y, lab in ((1 / 24, "1 h"), (1, "1 day"), (7, "1 wk")):
        ax_qpe.axhline(y, color=GRID, lw=0.7, zorder=0)
        ax_qpe.text(61, y, lab, fontsize=8, color=INK2, va="center", clip_on=False)
    ax_qpe.set_yscale("log"); ax_qpe.set_ylim(3e-4, 100)
    ax_qpe.set_xlabel("active orbitals"); ax_qpe.set_ylabel("QPE time per energy (days)")
    ax_qpe.set_title("Fault-tolerant QPE", loc="left")
    ax_qpe.legend(loc="lower right", frameon=False)
    for ax in (ax_det, ax_qpe):
        ax.set_xlim(8, 61)
    panel_label(ax_det, "b", x=-0.25)


# ----------------------------------------------------------------------------- Case 3
def case3(axes):
    f = pd.read_csv(ROOT / "case3_qml/results/fold_scores.csv")
    e = pd.read_csv(ROOT / "case3_qml/results/fold_scores_extended_bandwidth.csv")
    e["model"] = "Quantum kernel SVM (extended grid)"
    f = pd.concat([f, e], ignore_index=True)
    order = ["LDA", "Logistic regression", "k-NN", "Random forest", "RBF-SVM",
             "Quantum kernel SVM", "Quantum kernel SVM (1024 shots)", "Quantum kernel SVM (extended grid)"]
    labels = ["LDA", "Logistic regression", "k-NN", "Random forest", "RBF-SVM",
              "Q-kernel, exact", "Q-kernel, 1,024 shots", "Q-kernel, wider grid"]
    tasks = [("pottery_region", "Pottery → region"), ("glass_site", "Glass → furnace"),
             ("trb_form", "TRB vessel → form")]
    y = np.arange(len(order))[::-1].astype(float)
    y[5:] -= 0.5  # gap between classical and quantum groups
    for i, (ax, (t, title)) in enumerate(zip(axes, tasks)):
        d = f[f.task == t]
        maj = d[d.model == "Majority class"].bal_acc.mean()
        ax.axvline(maj, color=INK2, lw=0.8, ls=(0, (3, 2)))
        ax.text(maj + 0.012, y[0] + 0.5, "majority class", fontsize=8, color=INK2, va="center")
        best = d[d.model.isin(order[:5])].groupby("model").bal_acc.mean().max()
        ax.axvline(best, color=CLASSICAL, lw=0.6, alpha=0.5, zorder=0)
        for j, m in enumerate(order):
            s = d[d.model == m].bal_acc
            lo, hi = np.percentile(s, [10, 90])
            c = QUANTUM if m.startswith("Quantum") else CLASSICAL
            ax.plot([lo, hi], [y[j]] * 2, color=c, lw=1.2, alpha=0.55, solid_capstyle="round")
            ax.plot(s.mean(), y[j], "o", ms=4.6, color=c, mec="white", mew=0.6, zorder=3)
            ax.text(1.005, y[j], f"{s.mean():.2f}", fontsize=8, color=INK, va="center", transform=ax.get_yaxis_transform())
        ax.set_xlim(0.3, 1.0); ax.set_ylim(y[-1] - 0.6, y[0] + 1.0)
        ax.set_yticks(y)
        ax.set_yticklabels(labels if i == 0 else [])
        ax.tick_params(axis="y", length=0)
        ax.grid(axis="x", color=GRID, lw=0.6); ax.set_axisbelow(True)
        ax.spines["left"].set_visible(False)
        ax.set_title(title, loc="left")
        ax.set_xlabel("balanced accuracy")
    panel_label(axes[0], "c", x=-0.75)


def fig1():
    fig = plt.figure(figsize=(6.55, 8.9))
    gs = fig.add_gridspec(3, 1, height_ratios=[1.0, 0.92, 1.0], hspace=0.5)
    g1 = gs[0].subgridspec(1, 3, wspace=0.08)
    case1([fig.add_subplot(g1[k]) for k in range(3)])
    g2 = gs[1].subgridspec(1, 2, wspace=0.55)
    case2(fig.add_subplot(g2[0]), fig.add_subplot(g2[1]))
    g3 = gs[2].subgridspec(1, 3, wspace=0.28)
    case3([fig.add_subplot(g3[k]) for k in range(3)])
    fig.savefig(OUT / "Fig1.pdf"); _preview(fig, "fig1_evidence")
    plt.close(fig)


# ----------------------------------------------------------------------------- Matrix
def fig2():
    m = pd.read_csv(ROOT / "usefulness_matrix/matrix.csv")
    colours = {"F": CLASSICAL, "N": NEUTRAL, "U": QUANTUM}
    # blue = favourable, grey = neutral, orange = unfavourable (diverging pair, grey midpoint)
    colours = {"F": "#257de0", "N": "#e3e3e3", "U": "#f47230"}
    text_col = {"F": "white", "N": INK, "U": INK}
    family = {"R1": "Optimisation", "R2": "Optimisation", "R3": "Optimisation", "R4": "Optimisation",
              "R5": "Sampling", "R6": "Machine learning", "R7": "Machine learning",
              "R8": "Simulation", "R9": "Simulation", "R10": "Simulation"}
    short_task = {
        "R1": "Seriation (path, linear)", "R2": "Seriation (path, linear)", "R3": "Seriation (inertia / 2-SUM)",
        "R4": "Routing and tourism matching", "R5": "Bayesian chronology (MCMC)",
        "R6": "Composition / shape classification", "R7": "Artefact image classification",
        "R8": "Cu–Cl corrosion molecules, small", "R9": "Cu–Cl corrosion molecules, large",
        "R10": "Corrosion surfaces and solids"}
    short_app = {"R1": "QAOA, Q-LNS", "R2": "Grover search", "R3": "Grover search", "R4": "QAOA hybrid",
                 "R5": "amplitude estimation", "R6": "quantum kernels", "R7": "hybrid QNN", "R8": "VQE",
                 "R9": "QPE", "R10": "QPE (first quantised)"}
    crit = ["C1", "C2", "C3", "C4", "C5"]
    crit_lab = ["C1", "C2", "C3", "C4", "C5"]
    n = len(m)
    fig, ax = plt.subplots(figsize=(6.85, 4.6))
    x0, cw, rh = 0.0, 1.0, 1.0
    for i, row in m.iterrows():
        yy = n - 1 - i
        for j, c in enumerate(crit):
            v = row[c]
            ax.add_patch(Rectangle((x0 + j * cw + 0.04, yy + 0.06), cw - 0.08, rh - 0.12, color=colours[v], lw=0))
            ax.text(x0 + j * cw + 0.5, yy + 0.5, v, ha="center", va="center", fontsize=8, fontweight="bold",
                    color=text_col[v])
        tag = "NISQ" if row.horizon == "near-term" else "FT"
        ax.text(-0.15, yy + 0.5, f"{short_task[row.id]}\n{short_app[row.id]}  [{tag}]", ha="right", va="center",
                fontsize=8, color=INK, linespacing=1.15)
        positive = row.id in ("R9", "R10")   # closest candidates: would pass if C1 and C2 were shown favourable
        ax.text(5.2, yy + 0.5, row.verdict + (" (closest)" if positive else ""), ha="left", va="center", fontsize=8,
                fontweight="bold" if positive else "normal", color=INK if positive else INK2)
    # family brackets
    fams = []
    for i, row in m.iterrows():
        f = family[row.id]
        if not fams or fams[-1][0] != f:
            fams.append([f, i, i])
        else:
            fams[-1][2] = i
    for f, a, b in fams:
        if a > 0:
            ax.plot([-4.6, 9.3], [n - a, n - a], color=INK2, lw=0.5, clip_on=False, zorder=0)
    for j, lab in enumerate(crit_lab):
        ax.text(j + 0.5, n + 0.12, lab, ha="center", va="bottom", fontsize=8, color=INK)
    ax.text(5.2, n + 0.12, "Verdict", ha="left", va="bottom", fontsize=8, color=INK)
    ax.set_xlim(-4.7, 9.3); ax.set_ylim(-0.2, n + 0.9); ax.axis("off")
    hs = [Patch(color=colours[k]) for k in "FNU"]
    ax.legend(hs, ["F  favourable", "N  neutral / mixed", "U  unfavourable"], loc="upper center",
              bbox_to_anchor=(0.5, 0.02), ncol=3, frameon=False, handlelength=1.2)
    ax.text(0.5, -0.11, "C1 classical difficulty · C2 type of speed-up · C3 resources · C4 input/output cost · "
            "C5 interpretive significance", transform=ax.transAxes, ha="center", va="top", fontsize=8, color=INK2)
    fig.savefig(OUT / "Fig2.pdf"); _preview(fig, "fig2_matrix")
    plt.close(fig)


# ----------------------------------------------------------------------------- Flowchart
def fig3():
    from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
    W, H = 6.75, 6.6
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    Q_FILL, EXIT_FILL, GOOD_FILL = "#f2f2f2", "#fde3d6", "#d6e7fa"   # grey, light orange, light blue
    qx, qw = 0.05, 3.9          # question column
    ex, ew = 4.45, 2.25          # exit column
    bh, gap = 0.72, 0.3
    fs = 8

    def box(x, y, w, h, text, fill, bold=False, edge=INK2):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.06",
                                    fc=fill, ec=edge, lw=0.6))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=INK,
                fontweight="bold" if bold else "normal", linespacing=1.2)

    def arrow(x0, y0, x1, y1, label=None, lpos="right"):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=7,
                                     lw=0.7, color=INK, shrinkA=0, shrinkB=0))
        if label:
            if lpos == "right":
                ax.text(x0 + 0.05, (y0 + y1) / 2, label, fontsize=fs, color=INK, va="center", ha="left")
            else:
                ax.text((x0 + x1) / 2, y0 + 0.04, label, fontsize=fs, color=INK, va="bottom", ha="center")

    qs = [
        ("Q1. Do classical methods (exact, heuristic or\napproximate) already give good enough answers\nat your problem size?",
         "Yes", "Use classical methods"),
        ("Q2. Would a better answer change the\ninterpretation or a conservation decision?",
         "No", "Use classical methods;\nimprove the model or data"),
        ("Q3. Is a quantum advantage established for this\nproblem class that remains plausible after the best\nclassical algorithms and end-to-end costs?",
         "No", "Not useful in the foreseeable\nfuture: overheads swamp the\ngain at archaeological sizes"),
        ("Q4. Are the costs of loading the data into\nquantum states and reading out the answer small?",
         "No", "Input and output costs are\nlikely to remove the advantage"),
        ("Q5. Does it need fault tolerance?\n(nearly always yes)",
         "No", "Check the claim very\ncarefully: no such case\nfound here"),
    ]
    down = ["No", "Yes", "Yes", "Yes", "Yes"]
    top = H - 0.05
    sh = 0.45
    box(qx, top - sh, qw, sh, "An archaeological computing problem", "#e3e3e3", bold=True)
    y = top - sh - gap
    cx = qx + qw / 2
    arrow(cx, top - sh, cx, y)
    for k, (q, lab, out) in enumerate(qs):
        box(qx, y - bh, qw, bh, q, Q_FILL)
        box(ex, y - bh, ew, bh, out, EXIT_FILL)
        arrow(qx + qw, y - bh / 2, ex, y - bh / 2, lab, lpos="above")
        y_next = y - bh - gap
        arrow(cx, y - bh, cx, y_next, down[k])
        y = y_next
    gh = 0.62
    box(qx, y - gh, qw, gh, "Plausible long-term candidate: commission a resource\nestimate and compare it with the best approximate\nclassical method",
        GOOD_FILL, bold=True)
    bottom = y - gh
    fig.set_size_inches(W, H)
    ax.set_ylim(bottom - 0.03, H)
    fig.set_size_inches(W, H - bottom + 0.03)
    ax.set_position([0, 0, 1, 1])
    fig.savefig(OUT / "Fig3.pdf"); _preview(fig, "fig3_flowchart")
    plt.close(fig)


if __name__ == "__main__":
    fig1()
    fig2()
    fig3()
    print("wrote Fig1.pdf, Fig2.pdf and Fig3.pdf to", OUT)
