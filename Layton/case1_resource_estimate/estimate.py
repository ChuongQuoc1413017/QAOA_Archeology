"""Case 1 resource estimate: fault-tolerant Grover search over orderings vs exact classical seriation solvers.

Question: is there any number of assemblages n at which a fault-tolerant quantum computer running Grover search
over the n!/2 orderings finds the exact optimum faster than the best exact classical algorithm on one CPU core?
For context, a third comparison covers the classical heuristics that Case 1 showed reach the best-known value.

Everything that favours the quantum side is chosen on purpose (see ASSUMPTIONS), so a "no crossover" result is
robust and a crossover is a best case.

Outputs (in ./results):  classical_timings.csv, resource_sweep.csv, dataset_table.csv, crossover.csv,
                          fig_case1_runtime.{png,pdf}
Run:  python estimate.py         (about 1-2 min; timings depend on the machine)
"""
import math
import os
import time

import numpy as np
import pandas as pd

from classical_exact import held_karp, inertia_brute, linear_dp

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results")
os.makedirs(OUT, exist_ok=True)
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))

ASSUMPTIONS = dict(
    w_bits=16,            # fixed-point bits per dissimilarity d_ij
    tof_times_s=(1e-6, 1e-5, 1e-4),  # time per Toffoli on the error-corrected machine: optimistic/mid/conservative
    phys_error=1e-3,      # physical error rate
    threshold=1e-2,       # surface-code threshold
    cycle_s=1e-6,         # surface-code cycle
    target_fail=0.01,     # allowed total logical failure probability
)
DATASETS = {"compiegne": 5, "merzbach": 8, "boves": 8, "nelson": 10, "farah": 16, "mississippi": 20,
            "zuni": 57, "munsingen": 59, "bornholm": 77}
TAU_COL = {1e-6: "quantum_s_1us", 1e-5: "quantum_s_10us", 1e-4: "quantum_s_100us"}
SEC_PER_YEAR = 3.156e7
AGE_UNIVERSE_S = 4.35e17


# ============================================================ 1. classical timings (measured, then fitted)
def rand_D(n, rng):
    X = rng.random((n, 6))
    return np.abs(X[:, None, :] - X[None, :, :]).sum(-1)


def timeit(f, D, reps=3):
    f(D)                                                     # compile / warm up
    best = np.inf
    for _ in range(reps):
        t = time.perf_counter(); f(D); best = min(best, time.perf_counter() - t)
    return best


def measure_classical():
    rng = np.random.default_rng(2026)
    rows = []
    for n in range(12, 22):
        rows.append(("path", n, timeit(held_karp, rand_D(n, rng), 2)))
    for n in range(12, 24):
        rows.append(("linear", n, timeit(linear_dp, rand_D(n, rng), 2)))
    for n in range(8, 13):
        rows.append(("inertia", n, timeit(inertia_brute, rand_D(n, rng), 1 if n >= 12 else 3)))
    df = pd.DataFrame(rows, columns=["objective", "n", "seconds"])
    df.to_csv(os.path.join(OUT, "classical_timings.csv"), index=False)
    return df


WORK = {"path": lambda n: 2.0 ** n * n * n,          # Held-Karp
        "linear": lambda n: 2.0 ** n * n,            # subset DP
        "inertia": lambda n: math.factorial(n) * n}  # enumeration with O(n) updates


def fit_constants(df):
    """Seconds per unit of work, from the three largest sizes measured (where overheads are smallest)."""
    k = {}
    for obj, g in df.groupby("objective"):
        g = g.sort_values("n").tail(3)
        k[obj] = float(np.median(g.seconds / g.n.map(WORK[obj])))
    return k


def classical_seconds(obj, n, k):
    return k[obj] * WORK[obj](n)


# ============================================================ 2. quantum cost model (Toffoli counts)
def qcost(n, obj, w=ASSUMPTIONS["w_bits"]):
    """Toffoli count of one Grover iteration and logical qubits, for the position encoding
    |p_1 ... p_n> (b = ceil(log2 n) bits each), with the d_ij as classical constants.

    Primitive costs (Gidney 2018 adder: an m-bit add or compare costs about m Toffolis):
      * permutation-state preparation by factorial-number-system unranking:  n^2 * b
      * per pair (i<j):  path    -> subtract b + test ==1 b + add constant W           = 2b + W
                         linear  -> subtract and absolute value 2b + (b x w)-constant multiply-accumulate b*W
                         inertia -> subtract b + square b^2 + (2b x w)-constant multiply-accumulate 2b*W
      * compare the cost with a threshold: W;   reflection about the start state: 2*prep + n*b
    One iteration = compute cost + compare + uncompute cost + reflection.
    """
    b = max(1, math.ceil(math.log2(n)))
    pairs = n * (n - 1) // 2
    W = w + 2 * b + math.ceil(math.log2(max(2, pairs)))       # accumulator width
    per_pair = {"path": 2 * b + W, "linear": 2 * b + b * W, "inertia": b + b * b + 2 * b * W}[obj]
    cost_eval = pairs * per_pair
    prep = n * n * b
    tof_iter = 2 * cost_eval + W + 2 * prep + n * b
    qubits = 2 * n * b + W + 4 * b + 10                       # positions + prep workspace + accumulator + temps
    return tof_iter, qubits


def grover_iterations(n):
    """Optimistic: known threshold, exactly 2 marked orders (an order and its reverse) among n!:
    (pi/4) sqrt(n!/2) (Boyer et al. 1998). Not knowing the threshold (Durr & Hoyer 1996) only adds a constant."""
    return (math.pi / 4) * math.sqrt(math.factorial(n) / 2)


def code_distance(qubits, total_tof, tof_time):
    A = ASSUMPTIONS
    cycles = total_tof * tof_time / A["cycle_s"]
    for d in range(3, 200, 2):
        pL = 0.1 * (A["phys_error"] / A["threshold"]) ** ((d + 1) / 2)    # per logical qubit per cycle
        if qubits * cycles * pL < A["target_fail"]:
            return d
    return np.nan


def quantum_row(n, obj):
    tof_iter, q = qcost(n, obj)
    it = grover_iterations(n)
    tot = it * tof_iter
    row = dict(n=n, objective=obj, grover_iterations=it, toffoli_per_iteration=tof_iter,
               total_toffoli=tot, logical_qubits=q)
    for tau in ASSUMPTIONS["tof_times_s"]:
        row[TAU_COL[tau]] = tot * tau
    d = code_distance(q, tot, ASSUMPTIONS["tof_times_s"][1])
    row["code_distance_mid"] = d
    row["physical_qubits_data_mid"] = 2 * d * d * q if d == d else np.nan   # data block only, no factories
    return row


# ============================================================ 3. heuristics (from the Case 1 results)
def heuristic_seconds():
    """Wall-clock of the multistart swap local search ('Inertia optimum' in E1), which reached the best-known
    inertia value on every dataset."""
    e1 = pd.read_csv(os.path.join(ROOT, "results", "e1_benchmarks.csv"))
    g = e1[e1.method == "Inertia optimum"].set_index("dataset")["seconds"]
    return g.to_dict()


# ============================================================ 4. sweep, crossover, figure
def fmt_time(s):
    if not np.isfinite(s):
        return "n/a"
    for unit, v in (("yr", SEC_PER_YEAR), ("d", 86400), ("h", 3600), ("min", 60), ("s", 1)):
        if s >= v:
            return f"{s / v:.3g} {unit}"
    return f"{s:.2g} s"


def main():
    meas = measure_classical()
    k = fit_constants(meas)
    print("classical seconds per unit work:", {o: f"{v:.3g}" for o, v in k.items()})

    rows = []
    for obj in ("path", "linear", "inertia"):
        for n in range(4, 81):
            r = quantum_row(n, obj)
            r["classical_exact_s"] = classical_seconds(obj, n, k)
            rows.append(r)
    sweep = pd.DataFrame(rows)
    sweep.to_csv(os.path.join(OUT, "resource_sweep.csv"), index=False)

    # crossover: smallest n >= 4 with quantum faster, per objective and Toffoli time
    cx = []
    for obj, g in sweep.groupby("objective"):
        for tau in ASSUMPTIONS["tof_times_s"]:
            col = TAU_COL[tau]
            win = g[g[col] < g.classical_exact_s]
            n_star = int(win.n.min()) if len(win) else None
            rec = dict(objective=obj, toffoli_time_s=tau, crossover_n=n_star)
            if n_star is not None:
                r = g[g.n == n_star].iloc[0]
                rec.update(quantum_s_at_crossover=r[col], classical_s_at_crossover=r.classical_exact_s,
                           logical_qubits=r.logical_qubits, total_toffoli=r.total_toffoli,
                           still_winning_at_n80=bool(g[g.n == 80].iloc[0][col] < g[g.n == 80].iloc[0].classical_exact_s))
            cx.append(rec)
    cx = pd.DataFrame(cx)
    cx.to_csv(os.path.join(OUT, "crossover.csv"), index=False)

    heur = heuristic_seconds()
    dt = []
    for name, n in DATASETS.items():
        for obj in ("path", "linear", "inertia"):
            r = sweep[(sweep.n == n) & (sweep.objective == obj)].iloc[0]
            dt.append(dict(dataset=name, n=n, objective=obj,
                           classical_exact_s=r.classical_exact_s,
                           quantum_s_1us=r["quantum_s_1us"],
                           quantum_s_10us=r["quantum_s_10us"],
                           logical_qubits=r.logical_qubits, total_toffoli=r.total_toffoli,
                           heuristic_best_known_s=heur.get(name, np.nan) if obj == "inertia" else np.nan))
    dt = pd.DataFrame(dt)
    dt.to_csv(os.path.join(OUT, "dataset_table.csv"), index=False)

    # ---------------- figure
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.8), sharey=True)
    for ax, obj in zip(axes, ("path", "linear", "inertia")):
        g = sweep[sweep.objective == obj]
        ax.fill_between(g.n, g["quantum_s_1us"], g["quantum_s_100us"], color="#7b5ea7", alpha=0.25, lw=0)
        ax.plot(g.n, g["quantum_s_10us"], color="#7b5ea7", lw=2, label="Grover, fault-tolerant (Toffoli 1–100 µs)")
        ax.plot(g.n, g.classical_exact_s, color="#2a7f62", lw=2,
                label={"path": "Held–Karp DP", "linear": "subset DP", "inertia": "enumeration"}[obj] + ", 1 CPU core")
        m = meas[meas.objective == obj]
        ax.scatter(m.n, m.seconds, color="#2a7f62", s=14, zorder=3)
        if obj == "inertia":
            hn = [DATASETS[d] for d in heur]; hs = list(heur.values())
            ax.scatter(hn, hs, marker="x", color="#c0392b", s=30, zorder=4, label="heuristic, best-known (E1)")
        for y, lab in ((3600, "1 h"), (SEC_PER_YEAR, "1 yr"), (AGE_UNIVERSE_S, "age of universe")):
            ax.axhline(y, color="0.6", lw=0.7, ls=":")
            ax.text(5, y * 1.6, lab, fontsize=7, color="0.4")
        for n in sorted(set(DATASETS.values())):
            ax.axvline(n, color="0.85", lw=0.6, zorder=0)
        ax.set_yscale("log"); ax.set_ylim(1e-5, 1e60); ax.set_xlim(4, 80)
        ax.set_title(obj); ax.set_xlabel("assemblages n")
        ax.legend(fontsize=7, loc="upper left", frameon=False)
    axes[0].set_ylabel("time to exact optimum (s)")
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(OUT, f"fig_case1_runtime.{ext}"), dpi=300)

    # ---------------- console summary
    print("\nCrossovers (smallest n where quantum is faster):")
    print(cx.to_string(index=False))
    print("\nDataset sizes (inertia):")
    s = dt[dt.objective == "inertia"].copy()
    for c in ("classical_exact_s", "quantum_s_1us", "quantum_s_10us", "heuristic_best_known_s"):
        s[c] = s[c].map(fmt_time)
    print(s[["dataset", "n", "classical_exact_s", "quantum_s_1us", "quantum_s_10us", "logical_qubits", "heuristic_best_known_s"]]
          .to_string(index=False))


if __name__ == "__main__":
    main()
