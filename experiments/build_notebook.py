"""Builds quantum_seriation_benchmark.ipynb (figures and tables from results/*.csv)."""
import sys
from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parent.parent
TEXT = {}  # interpretation paragraphs, filled from experiments/notebook_text.py if present
try:
    sys.path.insert(0, str(ROOT / "experiments"))
    from notebook_text import TEXT  # noqa: F811
except ImportError:
    pass

cells = []
md = lambda s: cells.append(nbf.v4.new_markdown_cell(s.strip()))  # noqa: E731
code = lambda s: cells.append(nbf.v4.new_code_cell(s.strip()))  # noqa: E731
t = lambda k: md(TEXT.get(k, f"*(interpretation `{k}` pending)*"))  # noqa: E731

md(r"""
# Quantum optimisation for archaeological seriation: a multi-continent benchmark

This notebook reproduces every table and figure of the paper from the CSV files written by
`experiments/e1`–`e5` (see `README.md`). It runs in under a minute because it only reads results;
set `RUN_EXPERIMENTS = True` to recompute them first (about 1–2 hours on a 10-core laptop).

| Section | Question | Experiment |
|---|---|---|
| 1 | Which real datasets, which ground truth? | `qseriate.data` |
| 2 | RQ1: Which seriation objective (path, linear, inertia) recovers known chronologies, and how do exact optima compare with standard methods? | E1, E2 |
| 3 | RQ2: Does constraint-preserving XY-QAOA work, and how does it scale with n? | E3 |
| 4 | RQ3: Up to what hardware error rate does it survive? | E4 |
| 5 | RQ4: Can small quantum solvers seriate full-size cemeteries? | E5, E2 |
| 6 | Limitations and reproducibility | – |

All data are real, published tables, downloaded from CRAN at fixed versions with SHA-256 checks.
""")

code(r"""
import subprocess, sys
from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT))
from qseriate import data, dissim, classical
from qseriate.metrics import compare_methods, bootstrap_ci
from qseriate.gate import cnot_count
gate_cnots = lambda n, p: cnot_count(n, p, "xy", "path")

RUN_EXPERIMENTS = False
if RUN_EXPERIMENTS:
    for s in ["e1_benchmarks", "e3_qaoa", "e4_noise", "e5_large", "e2_zuni_instances"]:
        subprocess.run([sys.executable, f"{s}.py"], cwd=ROOT / "experiments", check=True)

R = lambda name: pd.read_csv(ROOT / "results" / f"{name}.csv")
pd.set_option("display.width", 220); pd.set_option("display.max_columns", 30)

# Fixed method -> colour map (validated categorical palette, assigned in fixed order, never cycled)
PALETTE = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
METHODS = ["CA", "Spectral", "OLO", "Path optimum", "Linear optimum", "Inertia optimum",
           "QUBO + SA (path)", "QUBO + SA (inertia)", "Q-LNS (XY-QAOA, inertia)", "LNS (random, inertia)"]
# 10 methods > 8 hues: the two LNS variants reuse the inertia hue with a dashed style (composite encoding)
COLOR = dict(zip(METHODS, PALETTE + [PALETTE[5], PALETTE[5]]))
COLOR["Inertia optimum"] = PALETTE[5]; COLOR["QUBO + SA (inertia)"] = PALETTE[6]; COLOR["QUBO + SA (path)"] = PALETTE[7]
COLOR["Linear optimum"] = PALETTE[4]; COLOR["Path optimum"] = PALETTE[3]
STYLE = {m: ("--" if "LNS" in m else "-") for m in METHODS}
MARK = {m: ("s" if "Q-LNS" in m else "^" if "random" in m else "o") for m in METHODS}
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#e6e5e0", "grid.linewidth": 0.8, "axes.axisbelow": True,
                     "lines.linewidth": 2, "lines.markersize": 7, "font.size": 10, "figure.dpi": 110})
FIG = ROOT / "figures"; FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT / "experiments"))
import make_figures as figs   # journal-style Figs 2-5 (PDF + 600-dpi PNG in figures/)
""")

md("## 1. Data")
code(r"""
ds = data.load_all()
data.summary_table(ds)
""")
t("data")

md("## 2. RQ1 — accuracy against known chronologies")
md("### 2a. Every method on every benchmark (rows shuffled before any method sees them)")
code(r"""
e1 = R("e1_benchmarks")
truth = e1.dropna(subset=["abs_tau_b"])
tab = truth.pivot_table(index="method", columns="dataset", values="abs_tau_b").reindex(METHODS)
tab = tab[[c for c in ["compiegne", "merzbach", "boves", "nelson", "zuni", "bornholm"] if c in tab]]
display(tab.round(3).style.set_caption("|Kendall tau_b| with the true chronology (1 = perfect)")
        .format(na_rep="–", precision=3).background_gradient(cmap="Blues", vmin=0.5, vmax=1, axis=None))
for obj in ["path", "inertia"]:
    gap = e1.pivot_table(index="method", columns="dataset", values=f"{obj}_gap_pct").reindex(METHODS)
    display(gap.round(2).style.set_caption(f"{obj} objective: % above the best value found by any method")
            .format(na_rep="–", precision=2))
""")
t("e1")

md("### 2b. Bootstrap robustness (100 replicates per dataset)")
code(r"""
bt = R("e1_bootstrap")
figs.fig2_bootstrap(bt); plt.show()
bt.groupby(["dataset", "method"]).abs_tau_b.agg(["mean", lambda s: s.quantile(.025), lambda s: s.quantile(.975)]) \
  .set_axis(["mean", "2.5%", "97.5%"], axis=1).unstack("method").round(3)
""")
t("bootstrap")

md("### 2c. Dissimilarity sensitivity (path- and inertia-optimal orders, count datasets)")
code(r"""
R("e1_dissimilarity_sensitivity").pivot_table(index=["objective", "metric"], columns="dataset", values="abs_tau_b").round(3)
""")

md("### 2d. Statistical power: 200 random Zuni sub-problems scored against mean ceramic dates")
code(r"""
e2 = R("e2_zuni_instances")
figs.fig3_zuni(e2); plt.show()

tests = []
for n, g in e2.groupby("n"):
    meta, tbl = compare_methods(g, "abs_tau_b", reference="CA")
    tbl.insert(0, "n", n); tbl["friedman_p"] = meta["friedman_p"]; tests.append(tbl)
meta, tbl = compare_methods(e2.assign(instance=e2.instance), "abs_tau_b", reference="CA")
tbl.insert(0, "n", "all"); tbl["friedman_p"] = meta["friedman_p"]; tests.append(tbl)
stats = pd.concat(tests)
stats.to_csv(ROOT / "results" / "e2_significance_vs_CA.csv", index=False)
stats.round(4)
""")
t("e2")

md("## 3. RQ2 — XY-QAOA: correctness, mixer comparison and scaling")
md("### 3a. X- vs XY-mixer on gate-level circuits (n = 4, 16 qubits, four datasets)")
code(r"""
mx = R("e3_mixer_comparison_n4")
assert (mx.cnots_compiled == mx.cnots_formula).all(), "CNOT formula must match the compiled circuits"
display(mx[["dataset", "mixer", "p", "P_valid", "P_optimal", "enrich_vs_random_valid", "approx_ratio_given_valid",
            "cnots_compiled"]].round(4))
mx.groupby(["mixer", "p"])[["P_valid", "P_optimal", "enrich_vs_random_valid"]].mean().round(3)
""")
t("mixers")

md(r"""
### 3b. XY-QAOA on whole datasets, simulated exactly in the valid subspace
The swap mixer never leaves the $n!$-dimensional space of valid orderings, so the circuit on $n^2$ qubits
can be simulated exactly with $n!$ amplitudes (`qseriate/subspace.py`; equality with the PennyLane circuit
is a unit test). Nelson ($n=10$) is a 100-qubit circuit simulated with 3.6 million amplitudes.
""")
code(r"""
full = R("e3_xyqaoa_full_datasets")
full[["dataset", "objective", "n", "qubits", "p", "cnots", "P_optimal", "random_valid", "enrichment", "expected_gap_pct",
      "shots_for_99pct", "top_order_abs_tau_b"]].round(5)
""")
t("full")

md("### 3c. Scaling of the advantage with n (Zuni sub-problems)")
code(r"""
sc = R("e3_xyqaoa_scaling")
q8 = R("e2_zuni_xyqaoa_n8")
figs.fig4_scaling(sc); plt.show()
display(sc.groupby(["objective", "n", "p"])[["P_optimal", "enrichment", "approx_ratio"]].median().round(4).unstack("p"))
q8.groupby(["objective", "p"])[["P_optimal", "enrichment", "top_order_abs_tau_b"]].median().round(3)
""")
t("scaling")

md("### 3d. Why the XY mixer prefers the inertia criterion: landscape analysis (E8)")
code(r"""
figs.fig8_landscape(); plt.show()
L8, m8, T8 = figs.landscape_table()
display(T8.drop(columns="label").round(4))
L8.groupby(["objective", "n"])[["fdc", "autocorr", "local_min_frac", "near_opt_frac"]].median().round(5).unstack("objective")
""")
t("landscape")

md("## 4. RQ3 — noise")
code(r"""
nz = R("e4_noise_trajectories_n4")
figs.fig5_noise(nz); plt.show()
best = nz.sort_values("P_optimal", ascending=False).groupby(["dataset", "mixer", "p2"]).head(1).sort_values(["dataset", "mixer", "p2"])
best["beats_random_raw"] = best.P_optimal - 2 * best.P_optimal_se > 2 / 24
display(best[["dataset", "mixer", "p2", "p", "cnots", "P_valid", "P_optimal", "P_optimal_se", "P_optimal_given_valid", "beats_random_raw"]].round(4))
eb = R("e4_error_budget")
eb.insert(1, "objective", np.where(eb.cnots == [gate_cnots(n, p) for n, p in zip(eb.n, eb.p)], "path", "inertia"))
eb.round(6)
""")
t("noise")

md("### 4b. Compiled for a real device: IBM Fez noise model (E9)")
code(r"""
from scipy.stats import binomtest
e9 = R("e9_hardware")
e9["valid_shots"] = (e9.device_P_valid * e9.shots).round().astype(int)
e9["opt_shots"] = (e9.device_P_optimal * e9.shots).round().astype(int)
e9["p_vs_random_valid"] = [binomtest(o, v, r, alternative="greater").pvalue if v else np.nan
                           for o, v, r in zip(e9.opt_shots, e9.valid_shots, e9.random_valid_P_optimal)]
e9[["dataset", "n", "qubits", "p", "two_qubit_gates", "depth", "ideal_P_optimal", "device_P_valid",
    "uniform_bitstring_P_valid", "device_P_optimal_given_valid", "random_valid_P_optimal", "valid_shots",
    "p_vs_random_valid"]].round(4)
""")
t("hardware")

md("## 5. RQ4 — hybrid Q-LNS on full-size datasets")
code(r"""
e5 = R("e5_qlns_large")
main = e5[(e5.k.fillna(6) == 6)]
summ = (main.groupby(["dataset", "n", "objective", "solver"])
        .agg(mean_gap_pct=("gap_pct", "mean"), max_gap_pct=("gap_pct", "max"), abs_tau_b=("abs_tau_b", "mean"),
             shots=("shots_total", "mean"), seconds=("seconds", "mean"), window_P_opt=("mean_window_P_opt", "mean")))
display(summ.round(3))
display(e5[(e5.solver == "qaoa") & (e5.start == "spectral") & (e5.objective == "inertia")]
        [["dataset", "n", "k", "gap_pct", "abs_tau_b", "windows", "shots_total", "mean_window_P_opt", "seconds"]].round(3))
lns = e2[e2.method.str.contains("LNS")]
lns.assign(at_best=lns.inertia_gap_pct < 1e-6).groupby(["n", "method"]).agg(
    share_at_best=("at_best", "mean"), mean_gap_pct=("inertia_gap_pct", "mean"),
    mean_window_P_opt=("mean_window_P_opt", "mean")).round(4)
""")
t("qlns")

md("### 5b. Cost-fair comparison: is the quantum window solver worth its cost? (E6)")
code(r"""
import json
e6 = R("e6_fair_qlns_zuni"); e6L = R("e6_fair_qlns_large")
meta = json.load(open(ROOT / "results" / "e6_shared_angles.json"))
print("Shared angles trained once on", meta["train_windows"], "windows from", meta["train_sets"],
      f"-> one-off cost {meta['train_budget_queries']:,} queries")
figs.fig6_fair_qlns(e6); plt.show()
tab = (e6.groupby(["start", "solver"])
       .agg(at_best_pct=("at_best", lambda s: 100 * s.mean()), mean_gap_pct=("gap_pct", "mean"),
            budget_per_window=("budget_per_window", "median"), window_P_opt=("mean_window_P_opt", "mean"),
            abs_tau_b=("abs_tau_b", "mean")).round(3))
display(tab)
# paired test on reaching the best value: transferred-angle QAOA vs each 32-query control (McNemar, exact)
from scipy.stats import binomtest
pairs = []
for start, g in e6.groupby("start"):
    w = g.pivot_table(index="instance", columns="solver", values="at_best", aggfunc="first")
    for ctrl in ["random", "local"]:
        b = int((w.qaoa_fixed & ~w[ctrl]).sum()); c = int((~w.qaoa_fixed & w[ctrl]).sum())
        pairs.append(dict(start=start, control=ctrl, qaoa_fixed_only=b, control_only=c,
                          mcnemar_p=binomtest(b, b + c).pvalue if b + c else 1.0))
display(pd.DataFrame(pairs))
e6L.groupby(["dataset", "n", "solver"]).agg(mean_gap_pct=("gap_pct", "mean"), max_gap_pct=("gap_pct", "max"),
                                            at_best=("at_best", "mean")).round(3).unstack("solver")
""")
t("fair")

md("### 5c. Stronger baselines: classical window heuristics, Grover mixer, annealing on orderings (E7)")
code(r"""
w7 = R("e7_window_baselines"); g7 = R("e7_grover_vs_xy"); c7 = R("e7_perm_sa")
figs.fig7_baselines(w7, g7, sc); plt.show()
display(w7.groupby(["start", "solver", "budget"]).agg(at_best_pct=("at_best", lambda s: 100 * s.mean()),
        mean_gap_pct=("gap_pct", "mean"), window_P_opt=("mean_window_P_opt", "mean")).round(3))
pairs = []
for start, g in w7.groupby("start"):
    piv = g.assign(key=g.solver + "@" + g.budget.astype(str)).pivot_table(index="instance", columns="key",
                                                                           values="at_best", aggfunc="first").astype(bool)
    q = piv["qaoa_fixed@32"]
    for col in piv.columns.drop("qaoa_fixed@32"):
        b, c = int((q & ~piv[col]).sum()), int((~q & piv[col]).sum())
        pairs.append(dict(start=start, control=col, xy_only=b, control_only=c,
                          mcnemar_p=binomtest(b, b + c).pvalue if b + c else 1.0))
display(pd.DataFrame(pairs).round(5))
display(g7[g7.part == "full"].pivot_table(index=["dataset", "objective"], columns="p", values="enrichment").round(1))
c7.groupby(["scope", "method"]).agg(mean_gap_pct=("gap_pct", "mean"), max_gap_pct=("gap_pct", "max"),
                                     abs_tau_b=("abs_tau_b", "mean")).round(4)
""")
t("baselines")

md("## 5d. Review follow-ups: proofs, mixer design, stability, classical time-to-solution, penalty, noise-aware training, harder data")
t("theory")
code(r"""
e10 = R("e10_mixer_design")
display(e10[(e10.start == "uniform")].groupby(["objective", "mixer", "p", "n"]).agg(
    P_optimal=("P_optimal", "median"), cnots=("cnots", "first")).unstack("n").round(4))
e10[e10.p == 3].groupby(["objective", "mixer", "start", "n"]).P_optimal.median().unstack("n")
""")
t("mixer_design")
code(r"""
e11a = R("e11_x_vs_xy_subsets"); e11b = R("e11_multistart")
s0 = e11a[e11a.start == 0]
display(s0.groupby(["mixer", "objective", "p"]).agg(P_valid=("P_valid", "mean"), P_optimal_mean=("P_optimal", "mean"),
        P_optimal_min=("P_optimal", "min"), beats_random=("P_optimal", lambda v: (v > 2 / 24).mean())).round(4))
st = e11b[e11b.p == 3].groupby(["dataset", "objective"]).P_optimal
display(pd.DataFrame(dict(mean=st.mean(), sd=st.std(), lo=st.quantile(.025), hi=st.quantile(.975), runs=st.size())).round(4))
""")
t("stability")
code(r"""
figs.fig9_tts(); plt.show()
pen = R("e12_penalty_sensitivity")
pen.groupby(["objective", "factor"]).agg(valid_reads=("valid_reads", "mean"), mean_gap_pct=("gap_pct", "mean")).round(3)
""")
t("tts")
t("penalty")
code(r"""
R("e13_noise_aware").drop(columns="params").round(4)
""")
t("noise_aware")
code(r"""
e14 = R("e14_difficulty")
display(e14[e14.type_frac == 1].groupby(["dataset", "sample_frac", "method"]).abs_tau_b.mean().unstack("method").round(3))
e14[e14.sample_frac == 1].groupby(["type_frac", "method"]).abs_tau_b.mean().unstack("method").round(3)
""")
t("difficulty")

md("## 6. Application datasets (no ground truth): the sequences the method proposes")
code(r"""
for key in ["farah", "mississippi", "munsingen"]:
    d = ds[key]; D = dissim.default_dissimilarity(d.counts, d.kind)
    from qseriate.objectives import solve_objective
    from scipy.stats import kendalltau
    o = solve_objective(D, "inertia", restarts=300, inits=[classical.spectral_order(D)])
    ca = classical.ca_order(d.counts)
    print(f"{d.name}: inertia-optimal order; |tau_b| agreement with the CA order = "
          f"{abs(kendalltau(np.argsort(o), np.argsort(ca)).statistic):.3f}")
    print("   ", " - ".join(d.counts.index[o]))
""")
t("apps")

md("## 7. Limitations and reproducibility")
t("limits")

nb = nbf.v4.new_notebook()
nb["cells"] = cells
nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nbf.write(nb, ROOT / "quantum_seriation_benchmark.ipynb")
print("wrote quantum_seriation_benchmark.ipynb")
