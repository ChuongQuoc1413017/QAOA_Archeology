import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import nbformat as nbf
from d_common import new, md, code, SETUP

src = open(os.path.join(os.path.dirname(__file__), "build_summary.py")).read()
# reuse the three-panel evidence figure from the first summary notebook (patched version of the Case 2 panel)
pan_a = src.index("from scipy import stats"); pan_b = src.index("fig.tight_layout(); plt.show()") + len("fig.tight_layout(); plt.show()")
PANELS = src[pan_a:pan_b]
patch = open(os.path.join(os.path.dirname(__file__), "patch_summary.py")).read()
new_c2 = patch[patch.index("new = '''") + 9: patch.index("'''\nopen(p")].replace("\\\\n", "\\n")
a = PANELS.index("# Case 2\n"); b = PANELS.index("# Case 3\n")
PANELS = PANELS[:a] + new_c2 + PANELS[b:]
PANELS = PANELS.replace('ax.text(9, 3e12, "largest exact CI ever', 'ax.text(36, 2e10, "largest exact CI ever')

nb = new()
md(nb, r'''
# The usefulness matrix in detail · Bringing the three cases together

This notebook explains the **usefulness matrix**, the main synthesis of the audit, step by step:

1. what question the matrix answers, and what its **rows** (task × quantum approach) and **columns** (criteria) are;
2. the **rating rules**: what counts as favourable (F), neutral (N) or unfavourable (U) for each criterion;
3. **how the verdict follows** from the ratings, checked in code;
4. the full matrix, then **every row explained**: the archaeological task, the role quantum would play, the
   evidence, and the five ratings;
5. the **evidence** from the three case studies, side by side;
6. the **patterns** across the matrix and the answer to the research question;
7. a **decision framework** and a **checklist** for anyone assessing a new "quantum archaeology" claim.

Every number is read from saved results in `../../usefulness_matrix/` and the three case folders, so this notebook
stays in step with them. The detailed case notebooks in this folder (`1_…`, `2_…`, `3_…`) explain each case in full.
''')
code(nb, SETUP + r'''
M = os.path.join(LAYTON, "usefulness_matrix")
C1R = os.path.join(LAYTON, "case1_resource_estimate", "results")
C2R = os.path.join(LAYTON, "case2_chemistry", "results")
C3R = os.path.join(LAYTON, "case3_qml", "results")
mat = pd.read_csv(os.path.join(M, "matrix.csv"))
CRIT = ["C1", "C2", "C3", "C4", "C5"]
COL = {"F": "background-color:#2a7f62;color:white", "N": "background-color:#e3b448", "U": "background-color:#c0392b;color:white"}
''')

# --------------------------------------------------------------- 1
md(nb, r'''
## 1 · What the matrix answers

The research question of the audit (from `../../scope_memo.md`):

> *For which archaeological computational problems could quantum algorithms plausibly beat the best classical
> methods, under what resource assumptions, and would a better solution change the archaeological interpretation?*

"Quantum computing for archaeology" is not one thing. A judgement only makes sense for a specific **pairing**:
an archaeological task, a quantum approach, and a hardware horizon.

* **Rows: 10 pairings.** Six archaeological task families, each paired with the quantum approach proposed for it.
  * **Near-term** (NISQ): today's noisy machines with tens to hundreds of qubits and no error correction. The
    approaches are QAOA, VQE, quantum kernels and hybrid quantum neural networks.
  * **Fault-tolerant**: future error-corrected machines, where one logical qubit is built from thousands of physical
    ones. The approaches are Grover search, quantum Monte Carlo and quantum phase estimation.
* **Columns: five criteria, C1–C5.** Together they cover the whole chain from "is the problem hard?" to "does the
  answer matter archaeologically?".
* **Evidence comes in three strengths.**
  * Our own case studies: Cases 1–3.
  * Published empirical studies, appraised in the rapid review (D1–D8, A1).
  * Theory only.
''')
code(nb, r'''
display(mat[["id", "task", "approach", "horizon", "evidence"]].style.hide(axis="index")
        .set_properties(**{"text-align": "left"}))
''')

# --------------------------------------------------------------- 2
md(nb, r'''
## 2 · The five criteria and their rating rules

Each criterion asks one question, and each answer is rated **F** (favourable to quantum), **N** (neutral, mixed or
not assessed) or **U** (unfavourable).

| | criterion | the question | **F** if… | **N** if… | **U** if… |
|---|---|---|---|---|---|
| **C1** | classical difficulty | Is the problem actually hard for the best classical methods at archaeological sizes? | no classical method (exact, heuristic or approximate) is good enough at realistic sizes | exact methods fail, but heuristics or approximations do well | exact or approximate classical methods solve it in seconds |
| **C2** | type of speed-up | What kind of quantum advantage is known for this problem class? | super-quadratic: polynomial vs. exponential or combinatorial | quadratic (Grover, amplitude estimation) | heuristic only, or no gain over the best classical algorithm |
| **C3** | resources | What would it cost (qubits, gates, shots, time), compared with the classical run time? | runs faster than classical on modest hardware | needs a large fault-tolerant machine, but run time is competitive (hours to days) | never faster, or needs impractical resources |
| **C4** | input / output | Can the data be loaded and the answer read out cheaply? | small classical input (constants, integrals) and a compact output | one side is costly (many shots), or not assessed | a large dataset must be encoded, and cost grows with its size |
| **C5** | archaeological payoff | Would a better answer change the interpretation or a decision? | yes, directly | indirectly, or not assessed | evidence shows it would not |

**Why these five?** Each one is a known way for a claimed quantum advantage to vanish:
* **C1:** the problem was never hard.
* **C2:** the speed-up is too small to survive error correction (Babbush et al. 2021).
* **C3:** the machine is too big or too slow.
* **C4:** loading the data eats the gain (Aaronson 2015).
* **C5:** the answer did not matter.

A useful application has to get past all five.
''')

# --------------------------------------------------------------- 3
md(nb, r'''
## 3 · How the verdict follows from the ratings

The verdicts are not a vote count. **C1 and C2 act as gates**: if the problem is not hard, or no real speed-up is
known, no amount of hardware helps. The rule:

1. If **C1 and C2 are both F**, the pairing is a candidate. **C3** then decides the horizon:
   * C3 = N gives **conditionally useful, long-term**;
   * C3 = U gives **long-term only**.
2. Otherwise the pairing is not useful. The wording reflects the strength of the evidence:
   * our own case study: **not useful**;
   * published empirical studies only: **not useful on current evidence**;
   * theory only: **unlikely to be useful**.

**C1 and C2 are judged against the best classical method in use, approximate methods included**, not only against
exact ones. C4 and C5 do not change the verdict; they show what an advantage would be worth.

Two details of the wording:
* **R9** (QPE for copper-chloride molecules) is a case-study row, but its gate ratings (C1 = C2 = N) do not come from
  the case study: they rest on the published comparison with approximate methods (Lee et al. 2023), which we did
  not run. Its verdict is therefore worded **not useful on current evidence**.
* **R9 and R10** are marked **(closest)**: they are the only pairings with a better-than-quadratic advantage over
  *exact* classical methods, and they would become conditionally useful, long term, if approximate classical
  methods were shown to fail for them. No other row is in that position.

The cell applies this rule to the ratings and checks it against the verdicts recorded in `matrix.csv`.
''')
code(nb, r'''
def evidence_kind(ev):
    # a case-study row whose gate ratings rest on a published comparison (R9: Lee et al. 2023) counts as published
    if "Case" in ev and "et al." not in ev: return "own case study"
    if "Case" in ev: return "case study + published comparison"
    if "Literature only" in ev: return "theory only"
    return "published studies"

def verdict_rule(r):
    if r.C1 == "F" and r.C2 == "F":
        return {"N": "Conditionally useful, long-term", "U": "Long-term only"}.get(r.C3, "Useful")
    return {"own case study": "Not useful", "published studies": "Not useful on current evidence",
            "case study + published comparison": "Not useful on current evidence",
            "theory only": "Unlikely to be useful"}[evidence_kind(r.evidence)]

CLOSEST = {"R9", "R10"}

chk = mat[["id", "task", "approach"] + CRIT + ["evidence", "verdict"]].copy()
chk["evidence kind"] = chk.evidence.map(evidence_kind)
chk["verdict from rule"] = chk.apply(verdict_rule, axis=1)
chk["agrees"] = chk["verdict from rule"] == chk.verdict
display(chk.drop(columns="evidence").style.map(lambda v: COL.get(v, ""), subset=CRIT).hide(axis="index"))
print("Rule reproduces all recorded verdicts:", bool(chk.agrees.all()))
print("Pairings that pass the C1/C2 gates:", int(((mat.C1 == "F") & (mat.C2 == "F")).sum()))
mat["verdict_shown"] = [v + (" (closest)" if i in CLOSEST else "") for i, v in zip(mat.id, mat.verdict)]
''')

md(nb, r'''
### Robustness of the verdicts

The ratings are our own judgements, so the cell below counts how many one-level changes (U → N or N → F) in C1 and
C2 it would take to move each pairing through the gates, i.e. to change its verdict. C3–C5 cannot change a verdict
on their own.
''')
code(nb, r'''
STEP = {"F": 0, "N": 1, "U": 2}
rob = mat[["id", "task", "approach", "C1", "C2", "verdict_shown"]].copy()
rob["changes needed"] = rob.C1.map(STEP) + rob.C2.map(STEP)
display(rob.sort_values(["changes needed", "id"]).style.map(lambda v: COL.get(v, ""), subset=["C1", "C2"]).hide(axis="index"))
print(rob.groupby("changes needed").id.apply(list).to_string())
''')
md(nb, r'''
No verdict changes with a single changed rating. Inertia seriation with Grover search (R3) and the two chemistry
pairings (R9, R10) would need two changes each (C1 and C2 raised to F); for R3 that would also leave C3 = U, so it
would at most become "long-term only". Bayesian chronology (R5) would need three, and the other rows four.
''')

# --------------------------------------------------------------- 4
md(nb, r'''
## 4 · The matrix
''')
code(nb, r'''
display(Image(os.path.join(M, "fig_usefulness_matrix.png"), width=1000))
counts = mat[CRIT].apply(pd.Series.value_counts).fillna(0).astype(int).reindex(["F", "N", "U"])
display(counts.style.set_caption("Number of F / N / U ratings per criterion (10 pairings)"))
''')

md(nb, r'''
## 5 · Every row explained

The rows are grouped by archaeological task. For each one the notebook gives: the task in plain words, the role
the quantum computer would play, the evidence, and the five ratings with their reasons.
''')
code(nb, r'''
CONTEXT = {
 "R1": ("Relative dating by **seriation**: order graves, pits or layers so that artefact types rise and fall smoothly (Case 1).",
        "QAOA searches over orderings encoded as an n×n grid of qubits (n² qubits), with penalties for invalid grids; Q-LNS re-optimises small windows."),
 "R2": ("The same seriation task, with the path (neighbour-sum) and linear objectives.",
        "Grover search over all n!/2 orderings on an error-corrected machine, computing the objective reversibly inside the oracle."),
 "R3": ("The same seriation task, with the inertia (2-SUM) objective, the one with no fast exact classical algorithm.",
        "Grover search, as in R2. This is the best case for quantum, because the classical rival is enumeration."),
 "R4": ("Other ordering and matching problems in heritage: visitor routes, tourism matching (rapid review D5, D6).",
        "Hybrid QAOA-type heuristics on small blocks, run in simulation."),
 "R5": ("**Bayesian chronology**: combining radiocarbon dates with stratigraphy in OxCal-type models, solved by MCMC sampling.",
        "Quantum amplitude estimation could estimate posterior quantities with quadratically fewer samples (Montanaro 2015)."),
 "R6": ("**Provenance and typology**: assigning sherds, glass or vessels to sources or forms from chemistry or shape (Case 3).",
        "A quantum kernel replaces the similarity measure inside an SVM: each object becomes a 4–8 qubit state, and similarity is the state overlap."),
 "R7": ("Classifying **images** of artefacts (museum objects, decorations) (rapid review D1, D4).",
        "A small quantum layer (8–10 qubits) inserted into a classical neural network."),
 "R8": ("The **chemistry of copper-chloride corrosion**: energies of the copper chlorides behind bronze disease (Case 2), small models.",
        "VQE finds the ground-state energy of a small active space (8–12 qubits) with a parameterised circuit and a classical optimiser."),
 "R9": ("The same chemistry, with active spaces too large for exact classical methods (> about 24 orbitals).",
        "Quantum phase estimation on an error-corrected machine reads out the exact energy, with cost polynomial in the number of orbitals."),
 "R10": ("Real copper-chloride corrosion layers: **surfaces and solids**, the setting in which conservation chemistry actually happens.",
         "Quantum phase estimation for periodic systems (first quantisation), as estimated by Nguyen et al. (2026, rapid review A1)."),
}
for _, r in mat.iterrows():
    task, role = CONTEXT[r.id]
    badge = " ".join(f"`{c}={r[c]}`" for c in CRIT)
    lines = [f"### {r.id} · {r.approach} ({r.horizon})",
             f"**Task.** {task}  ",
             f"**Role of quantum.** {role}  ",
             f"**Evidence.** {r.evidence}  ",
             f"**Ratings.** {badge} → **{r.verdict_shown}**", ""]
    lines += [f"- **{c}** ({r[c]}): {r[c + '_reason']}" for c in CRIT]
    display(Markdown("\n".join(lines)))
''')

# --------------------------------------------------------------- 6
md(nb, r'''
## 6 · The evidence from the three case studies

Each panel shows the comparison that decides that case's ratings:
* **Case 1:** time to the exact seriation optimum, Grover against the best exact classical method (rows R2, R3).
* **Case 2:** determinants exact classical CI must handle, against QPE run time beyond that limit (R8, R9).
* **Case 3:** quantum kernel minus RBF-SVM balanced accuracy, with 95 % intervals from the corrected t-test (R6).
''')
code(nb, PANELS)
md(nb, r'''
### Key numbers behind the case-study rows
''')
code(nb, r'''
cx = pd.read_csv(os.path.join(C1R, "crossover.csv")); inert = cx[cx.objective == "inertia"].set_index("toffoli_time_s")
vqe = pd.read_csv(os.path.join(C2R, "vqe.csv"))
beyond = q[q.beyond_exact_classical]
summ3 = pd.read_csv(os.path.join(C3R, "summary.csv")); cost3 = pd.read_csv(os.path.join(C3R, "cost.csv"))
best_classical = summ3[~summ3.model.str.contains("Quantum|Majority")].groupby("task").bal_acc_mean.max()
qk = summ3[summ3.model == "Quantum kernel SVM"].set_index("task").bal_acc_mean
rows = [
  ("R1", "Case 1 · seriation", "near-term QAOA", "P(valid) = 0 at n = 4 on the IBM Fez noise model; 12k–30k shots at n = 10", "Not useful"),
  ("R2, R3", "Case 1 · seriation", "fault-tolerant Grover",
   f"path/linear: never faster; inertia: crossover n = {int(inert.loc[1e-6].crossover_n)}–{int(inert.loc[1e-4].crossover_n)}, "
   f"quantum run {inert.loc[1e-6].quantum_s_at_crossover/86400:.0f} days to {inert.loc[1e-4].quantum_s_at_crossover/3.156e7:.0f} years", "Not useful"),
  ("R8", "Case 2 · chemistry", "near-term VQE",
   f"reaches the exact active-space energy (max error {vqe.err_mHa.max():.2f} mHa), which CASCI gets in ≤ {vqe.casci_s.max():.2f} s; "
   f"{vqe.shots_chem_acc_naive.min():.0e}–{vqe.shots_chem_acc_naive.max():.0e} shots per energy", "Not useful"),
  ("R9", "Case 2 · chemistry", "fault-tolerant QPE",
   f"beyond exact CI: {beyond.logical_qubits.min()}–{beyond.logical_qubits.max()} logical qubits, "
   f"{beyond.toffoli.min():.1e}–{beyond.toffoli.max():.1e} Toffolis, {beyond.qpe_days_tau10us.min()*24:.0f} h – {beyond.qpe_days_tau10us.max():.1f} d at 10 µs",
   "Not useful on current evidence (closest)"),
  ("R6", "Case 3 · classification", "quantum kernels",
   "balanced accuracy, quantum vs best classical: " + ", ".join(f"{t.split('_')[0]} {qk[t]:.2f} vs {best_classical[t]:.2f}" for t in qk.index)
   + f"; {cost3.total_shots.min():.0e}–{cost3.total_shots.max():.0e} shots per fit", "Not useful"),
]
display(pd.DataFrame(rows, columns=["rows", "case", "approach", "key evidence", "verdict"]).style.hide(axis="index")
        .set_properties(**{"text-align": "left"}))
''')
md(nb, r'''
### The rows that rest on the literature (R4, R5, R7, R10)

The rapid review (`../../lit_scan/`) found eight studies applying quantum computing to archaeology or heritage. The
full texts of four were appraised (D2, D3, D4, D6). They show a consistent pattern:
* **simulation only**, with no real hardware or noisy results;
* a **small, classically simulable** quantum part (2–10 qubits, at most 20 per block);
* **strong classical models win**, or the reported gains are small and lack variance estimates;
* **three of four author teams do not claim an advantage**.

These rows are therefore rated less confidently than the case-study rows. R10 rests on one detailed resource
estimate for corrosion on surfaces (Nguyen et al. 2026).
''')

# --------------------------------------------------------------- 7
md(nb, r'''
## 7 · Patterns across the matrix
''')
code(nb, r'''
by_h = mat.groupby("horizon")[CRIT].agg(lambda s: "".join(sorted(s, key="FNU".index)))
display(by_h.style.set_caption("All ratings per criterion, by hardware horizon (each letter is one pairing)"))
fig, ax = plt.subplots(figsize=(7, 3))
left = np.zeros(len(CRIT))
for lab, col in (("F", "#2a7f62"), ("N", "#e3b448"), ("U", "#c0392b")):
    v = counts.loc[lab].to_numpy(); ax.barh(CRIT, v, left=left, color=col, label=lab); left += v
ax.invert_yaxis(); ax.set_xlabel("number of pairings"); ax.legend(frameon=False, ncol=3, loc="lower right"); plt.show()
''')
md(nb, r'''
1. **No pairing passes the gates.** Every row is not useful, not useful on current evidence, or unlikely to be
   useful. The two that **come closest** are fault-tolerant quantum chemistry of copper-chloride corrosion (R9
   molecules, R10 surfaces and solids), rated N on C1 and C2 because approximate classical methods have not been
   shown to fail for them.
2. **Every near-term approach (QAOA, VQE, quantum kernels, hybrid networks) is U on C1, C2 and C3 at once.** In
   every case a classical method gives the same or a better answer in milliseconds.
3. **C2, the type of speed-up, is the decisive column.**
   * Heuristic or quadratic speed-ups (optimisation, classification, Monte Carlo) are too small to beat the slow
     gates of error-corrected machines at archaeological sizes.
   * Only the simulation of correlated electrons has a better-than-quadratic separation, and only from *exact*
     classical methods; whether it survives against the best approximate methods is not settled (Lee et al. 2023).
     There is therefore no F in column C2.
4. **C5, the archaeological payoff, is never F.**
   * For seriation, the objective matters more than the optimiser.
   * For classification, the groupings are the same.
   * For chemistry, the benefit to conservation is indirect.
5. **C4 (input/output) has the most F ratings (4 of 10).** But a good rating on data loading is not enough on its
   own: Grover for seriation (R2, R3) is F on C4 and still fails on C1–C3 and C5.

## 8 · The answer to the research question

* **Which problems?** On current evidence, none of the ten pairings. The closest is the electronic-structure
  chemistry of copper-chloride corrosion, for active spaces beyond exact classical methods, and it would need a
  demonstration that DMRG, selected CI and similar approximate methods fail for these systems.
* **Under what resource assumptions?** Even then, a fault-tolerant machine with about 1,400–5,100 logical qubits
  (millions of physical qubits) for molecules, and up to about 39,000 logical qubits for surfaces, running for hours
  to days per energy.
* **Would a better solution change the interpretation?** Not directly. It would sharpen the chemistry that
  conservation science rests on. For the core inferential tasks of archaeology (dating, provenance, typology),
  there is no case for quantum computing: these problems are not hard in the way quantum computers help with.
* **The most immediate link between quantum computing and heritage** is not an algorithm. It is the need to move
  digital archives to post-quantum cryptography (Trček 2025). Quantum *sensing* (magnetometry, gravimetry) is a
  separate technology, outside this audit, that may matter more in the field.
''')

# --------------------------------------------------------------- 9
md(nb, r'''
## 9 · A decision framework for new problems

```mermaid
flowchart TD
    A[Archaeological computing problem] --> B{"Q1 Do classical methods already<br>give good-enough answers at your size?"}
    B -- Yes --> X1[Use classical methods]
    B -- No --> C{"Q2 Would a better answer change<br>the interpretation or a decision?"}
    C -- No --> X2[Improve the model or the data instead]
    C -- Yes --> D{"Q3 Known better-than-quadratic<br>quantum speed-up for this class?"}
    D -- "No (QAOA, VQE, QML, Grover, Monte Carlo)" --> X3[Not useful in the foreseeable future]
    D -- "Yes (simulating correlated electrons)" --> E{"Q4 Small classical input<br>rather than a large dataset?"}
    E -- No --> X4[Data loading likely removes the advantage]
    E -- Yes --> X5[Long-term candidate: commission a resource estimate<br>and compare with the best approximate classical method]
```

The same logic in words (Q1–Q4 correspond to C1, C5, C2 and C4; C3 is the final resource estimate):
* **Q1, is it actually hard?** Try exact solvers, standard heuristics and approximations at your real size first.
* **Q2, does accuracy matter archaeologically?** If the interpretation is limited by the data or the model, a better
  solver will not help.
* **Q3, what kind of speed-up?** Heuristic and quadratic speed-ups do not survive error-correction overheads at
  these sizes.
* **Q4, is the input small?** Quantum computers are slow at loading large classical datasets.
* **When?** Every credible case needs fault-tolerant machines with thousands of logical qubits.

## 10 · A checklist for judging a claimed "quantum advantage" in archaeology

These controls were repeatedly missing in the studies we appraised. A convincing study should report all of them.

| control | what it guards against | where it was missing |
|---|---|---|
| majority-class or chance baseline | a model that barely beats guessing | D2 |
| strong classical baselines with the **same tuning budget** | an unfair comparison | D3, D4 |
| exact or best-known classical optimum (optimisation tasks) | beating only weak heuristics | present in D6, and it beat every heuristic |
| classical replacement of matching size for any quantum layer | crediting quantum for what the network does | D4, D6 |
| repeated cross-validation or several seeds, with a significance test | noise mistaken for an effect | D4 |
| no tuning on the test set | optimistic bias | D4 |
| finite shots and noise, or a resource estimate | results that only hold in ideal simulation | all four full texts |
| a statement on whether the quantum part is classically simulable | "quantum" results a laptop reproduces | all four |
| public code and data | results nobody can check | not checked systematically |

## 11 · Limits of the audit
* **Small datasets.** Three case studies on small datasets and gas-phase molecules. Rows R4, R5, R7 and R10 rest on
  the literature only.
* **Seriation references.** The Zuni (mean ceramic dates computed from the same counts) and Bornholm (typological
  sub-periods) reference orders are not independent of the data.
* **Approximate chemistry not run.** No approximate classical method beyond CCSD(T) (e.g. DMRG, selected CI) was run
  in Case 2; this is exactly what keeps R9 and R10 from passing the gates.
* **Hand-counted gates.** Case 1's gate counts are hand-counted (an error of 2–10× moves the crossover by 1–2
  assemblages). Case 2 relies on PennyLane's estimator and assumes a good initial state. Neither includes
  magic-state factories, which favours quantum.
* **Rapid review.** The literature scan was a rapid review by one AI-assisted reviewer. One key paper (D1) could not
  be retrieved.
* **References.** Some reference co-author lists were completed from memory and must be checked before
  publication.

Further reading in this project: `../../scope_memo.md`, `../../lit_scan/rapid_review.md`,
`../../lit_scan/fulltext_appraisal.md`, `../../usefulness_matrix/README.md`.
''')
nbf.write(nb, sys.argv[1])
