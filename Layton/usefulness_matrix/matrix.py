"""Usefulness matrix: archaeological task x quantum approach, rated on criteria C1-C5 of the scope memo.

Ratings: F = favourable to quantum, N = neutral or mixed, U = unfavourable.

Verdict rule (manuscript section 2.2): a computational verdict from C1-C4 (C1 and C2 are gates, an unfavourable C4
removes an advantage end to end, C3 sets the horizon) and an archaeological verdict from C5. A pairing is useful only
if both are positive. steps_to_useful counts the one-level upgrades needed to reach a useful verdict.  Each cell carries a one-line reason and
the evidence it rests on (case study, rapid-review item, or cited literature).  Writes matrix.csv and
fig_usefulness_matrix.{png,pdf}.
"""
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))

ROWS = [
    # id, task, approach, horizon, evidence, verdict, then (rating, reason) for C1..C5
    ("R1", "Seriation: path and linear objectives", "QAOA / Q-LNS", "near-term", "Case 1 (E1-E14)",
     "Not useful",
     ("U", "Exact DP solves n ≤ ~25; heuristics reach best-known in < 1 s"),
     ("U", "Heuristic only; no proven speed-up"),
     ("U", "P(valid) = 0 already at n = 4 on a Fez noise model; 12k-30k shots at n = 10"),
     ("N", "Dissimilarities are classical constants; answer needs many shots"),
     ("U", "Objective matters more than solver; path optimum is poor on large sets")),
    ("R2", "Seriation: path and linear objectives", "Grover search", "fault-tolerant", "Case 1 estimate",
     "Not useful",
     ("U", "As R1"),
     ("U", "√(n!) grows faster than the 2ⁿ of classical DP from n = 9"),
     ("U", "Never faster than Held-Karp or the subset DP at any n"),
     ("F", "Small classical input, one ordering out"),
     ("U", "As R1")),
    ("R3", "Seriation: inertia (2-SUM) objective", "Grover search", "fault-tolerant", "Case 1 estimate",
     "Not useful",
     ("N", "Exact enumeration infeasible beyond n ≈ 17, but heuristics reach best-known in < 1 s"),
     ("N", "Quadratic over enumeration only"),
     ("U", "Wins only at n ≈ 16-19 with days-decades of runtime, 185-254 logical qubits"),
     ("F", "Small classical input, one ordering out"),
     ("U", "Exact inertia optimum is no more accurate than correspondence analysis (Zuni, E2)")),
    ("R4", "Other ordering and routing tasks (visitor routes, heritage tourism matching)", "QAOA / hybrid", "near-term",
     "Rapid review D5, D6", "Not useful on current evidence",
     ("U", "MILP solves the small instances exactly and beat every heuristic (D6)"),
     ("U", "Heuristic; authors disclaim a quantum-complexity advantage (D6)"),
     ("U", "Simulator only, ≤ 20-qubit blocks; synthetic instances"),
     ("N", "Not assessed"),
     ("N", "Logistics, not archaeological inference")),
    ("R5", "Bayesian chronological models (radiocarbon, OxCal-type MCMC)", "Quantum Monte Carlo / amplitude estimation",
     "fault-tolerant", "Literature only (Montanaro 2015; Babbush et al. 2021)", "Unlikely to be useful",
     ("U", "Models run routinely in desktop software (Bronk Ramsey 2009)"),
     ("N", "At most quadratic in sampling error"),
     ("U", "Quadratic speed-ups need very long runs to beat classical hardware (Babbush et al. 2021)"),
     ("N", "Calibration curve and model must be built into the circuit"),
     ("U", "Sampling precision is rarely the limiting uncertainty; more samples would not change the chronology")),
    ("R6", "Classifying compositional or shape data (provenance, form)", "Quantum kernels / variational classifiers",
     "near-term", "Case 3; rapid review D2, D3", "Not useful",
     ("U", "LDA and logistic regression reach 0.82-0.96 balanced accuracy in < 1 ms"),
     ("U", "4-8 qubits are simulable exactly; no advantage expected (Slattery et al. 2023)"),
     ("U", "1-7 million shots per fit; kernel values concentrate"),
     ("U", "Kernel needs a number of circuits that grows with the square of the samples; data must be encoded"),
     ("U", "Never significantly better than classical (gains above 0.05 excluded on 2 of 3 tasks); same groupings")),
    ("R7", "Image classification of artefacts", "Hybrid quantum neural networks", "near-term",
     "Rapid review D1, D4 (literature only)", "Not useful on current evidence",
     ("U", "Classical CNN and transformer pipelines are mature"),
     ("U", "8-10-qubit layers inside large classical networks"),
     ("U", "Simulated only; claimed gains of +0.7-1.0 % F1 with no variance reported"),
     ("U", "Image features must be amplitude-encoded"),
     ("N", "Not assessed")),
    ("R8", "Copper-chloride corrosion molecules, small active spaces", "VQE", "near-term", "Case 2",
     "Not useful",
     ("U", "Exact CASCI solves these spaces in < 0.2 s"),
     ("U", "Heuristic; reaches but cannot exceed the exact active-space energy"),
     ("U", "5-36 million shots per energy; 268-1,422 two-qubit gates"),
     ("N", "Hamiltonian is classical input; energy needs many shots"),
     ("N", "Small active spaces miss most of the correlation energy")),
    ("R9", "Copper-chloride corrosion molecules, large active spaces", "Quantum phase estimation",
     "fault-tolerant", "Case 2; Lee et al. 2023", "Not useful on current evidence",
     ("N", "Exact CI infeasible beyond ~24 orbitals, but approximate methods (DMRG, selected CI, CCSD(T)) not shown to fail"),
     ("N", "Polynomial vs combinatorial only against exact methods; no shown separation from approximate methods (Lee et al. 2023)"),
     ("N", "1.4k-5.1k logical qubits, 10⁹-10¹⁰ Toffolis, hours-days, 2-11 million physical qubits"),
     ("F", "Few-million-number classical Hamiltonian in, one energy out"),
     ("N", "Indirect: informs corrosion and inhibitor chemistry, not conservation decisions directly")),
    ("R10", "Surfaces and solids (real corrosion layers)", "Quantum phase estimation (first quantization)",
     "fault-tolerant", "Rapid review A1 (Nguyen et al. 2026)", "Not useful on current evidence",
     ("N", "Periodic, strongly correlated systems are hard, but approximate classical methods not shown to fail"),
     ("N", "Polynomial vs combinatorial only against exact methods"),
     ("U", "2,292-38,598 logical qubits and 10¹³-10¹⁶ T gates"),
     ("F", "Small classical input"),
     ("N", "Indirect, as R9")),
]
CRIT = ["C1 Classical difficulty", "C2 Type of speed-up", "C3 Resources", "C4 Input/output", "C5 Interpretive significance"]


# Evidence level behind the deciding ratings of each row: our own case study, published studies, or theory only.
# It sets the wording of a negative verdict (rule step 3 in the manuscript, section 2.2).
EVIDENCE_LEVEL = {"R1": "case study", "R2": "case study", "R3": "case study", "R4": "literature", "R5": "theory",
                  "R6": "case study", "R7": "literature", "R8": "case study", "R9": "literature", "R10": "literature"}
LEVELS = "UNF"
USEFUL = ("Useful", "Conditionally useful, long-term", "Long-term only")


def computational_verdict(c1, c2, c3, c4):
    """C1 and C2 are gates; an unfavourable C4 removes an advantage end to end; C3 sets the horizon."""
    if c1 == "F" and c2 == "F" and c4 != "U":
        return {"F": "promising, near-term", "N": "promising, long-term", "U": "promising, long-term only"}[c3]
    return "not supported"


def archaeological_verdict(c5):
    return {"F": "direct payoff", "N": "indirect or uncertain payoff", "U": "no payoff"}[c5]


def verdict(c1, c2, c3, c4, c5, evidence):
    comp = computational_verdict(c1, c2, c3, c4)
    if comp == "not supported":
        return {"case study": "Not useful", "literature": "Not useful on current evidence",
                "theory": "Unlikely to be useful"}[evidence]
    if c5 == "U":
        return "Computationally promising, no archaeological payoff"
    return {"F": "Useful", "N": "Conditionally useful, long-term", "U": "Long-term only"}[c3]


def steps_to_useful(ratings, evidence):
    """Smallest number of one-level upgrades (U to N, N to F) across C1-C5 that gives a verdict in USEFUL."""
    from itertools import product
    best = None
    for cand in product(LEVELS, repeat=5):
        cost = 0
        for old, new in zip(ratings, cand):
            d = LEVELS.index(new) - LEVELS.index(old)
            if d < 0:
                cost = None
                break
            cost += d
        if cost is None:
            continue
        if verdict(*cand, evidence) in USEFUL and (best is None or cost < best):
            best = cost
    return best


def frame():
    recs = []
    for r in ROWS:
        rid, task, approach, horizon, evidence, _old_verdict, *cells = r
        rec = dict(id=rid, task=task, approach=approach, horizon=horizon, evidence=evidence,
                   evidence_level=EVIDENCE_LEVEL[rid])
        for c, (rating, why) in zip(CRIT, cells):
            rec[c.split()[0]] = rating
            rec[c.split()[0] + "_reason"] = why
        ratings = [rec[k] for k in ("C1", "C2", "C3", "C4", "C5")]
        rec["computational_verdict"] = computational_verdict(*ratings[:4])
        rec["archaeological_verdict"] = archaeological_verdict(ratings[4])
        rec["verdict"] = verdict(*ratings, rec["evidence_level"])
        rec["steps_to_useful"] = steps_to_useful(ratings, rec["evidence_level"])
        recs.append(rec)
    return pd.DataFrame(recs)


def figure(df):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    col = {"F": "#2a7f62", "N": "#e3b448", "U": "#c0392b"}
    lab = {"F": "favourable", "N": "neutral / mixed", "U": "unfavourable"}
    nrow, ncol = len(df), len(CRIT)
    fig, ax = plt.subplots(figsize=(12.5, 0.52 * nrow + 1.6))
    for i, r in df.iterrows():
        for j, c in enumerate(CRIT):
            k = r[c.split()[0]]
            ax.add_patch(Rectangle((j, nrow - 1 - i), 0.96, 0.9, color=col[k], alpha=0.85))
            ax.text(j + 0.48, nrow - 1 - i + 0.45, k, ha="center", va="center", color="white", fontsize=9,
                    fontweight="bold")
        ax.text(-0.08, nrow - 1 - i + 0.45, f"{r.task}\n{r.approach} ({r.horizon})", ha="right", va="center",
                fontsize=7.5)
        ax.text(ncol + 0.1, nrow - 1 - i + 0.45, r.verdict, ha="left", va="center", fontsize=8,
                fontweight="bold" if r.verdict in USEFUL else "normal")
    for j, c in enumerate(CRIT):
        ax.text(j + 0.48, nrow + 0.15, c.replace(" ", "\n", 1), ha="center", va="bottom", fontsize=8)
    ax.text(ncol + 0.1, nrow + 0.15, "Verdict", ha="left", va="bottom", fontsize=8)
    for k in ("F", "N", "U"):
        ax.add_patch(Rectangle((0, 0), 0, 0, color=col[k], label=lab[k]))
    ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.01), ncol=3, frameon=False, fontsize=8)
    ax.set_xlim(-0.05, ncol + 2.2); ax.set_ylim(-0.2, nrow + 1.0); ax.axis("off")
    fig.subplots_adjust(left=0.36, right=0.99, top=0.97, bottom=0.07)
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(HERE, f"fig_usefulness_matrix.{ext}"), dpi=300)


if __name__ == "__main__":
    df = frame()
    df.to_csv(os.path.join(HERE, "matrix.csv"), index=False)
    figure(df)
    print(df[["id", "C1", "C2", "C3", "C4", "C5", "evidence_level", "computational_verdict", "archaeological_verdict",
              "verdict", "steps_to_useful"]].to_string(index=False))
