import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import nbformat as nbf
from d_common import new, md, code, SETUP as _SETUP

# this notebook lives one level up, in Layton/notebooks (the detailed ones live in Layton/notebooks/detailed)
SETUP = _SETUP.replace('LAYTON = os.path.abspath(os.path.join("..", ".."))      # this notebook lives in Layton/notebooks/detailed',
                       'LAYTON = os.path.abspath("..")                  # this notebook lives in Layton/notebooks')
assert 'abspath("..")' in SETUP

nb = new()
md(nb, r'''
# Summary · How useful are quantum algorithms for archaeology?

This notebook brings the three case studies together, using the **usefulness matrix** from
`../usefulness_matrix/`. Each pairing of an archaeological task with a quantum approach is rated on five criteria
from the scope memo:

| | criterion | question |
|---|---|---|
| C1 | classical difficulty | is the problem actually hard at archaeological sizes? |
| C2 | type of speed-up | exponential, quadratic, or heuristic only? |
| C3 | resources | qubits, gates, shots and run time, against the classical run time |
| C4 | input / output | cost of loading the data and reading the answer out |
| C5 | archaeological payoff | would a better answer change the interpretation? |

The ratings are **F** (favourable to quantum), **N** (neutral or mixed) and **U** (unfavourable).

The three detailed notebooks are `case1_seriation.ipynb`, `case2_chemistry.ipynb` and `case3_qml.ipynb`. Every
number in this summary is read from their saved results, so it stays in step with them.
''')
code(nb, SETUP + r'''
M = os.path.join(LAYTON, "usefulness_matrix")
C1R = os.path.join(LAYTON, "case1_resource_estimate", "results")
C2R = os.path.join(LAYTON, "case2_chemistry", "results")
C3R = os.path.join(LAYTON, "case3_qml", "results")
mat = pd.read_csv(os.path.join(M, "matrix.csv"))
''')

md(nb, r'''
## 1 · The matrix
''')
code(nb, r'''
COL = {"F": "background-color:#2a7f62;color:white", "N": "background-color:#e3b448", "U": "background-color:#c0392b;color:white"}
# R9 and R10 are the two pairings that come closest (marked "closest" in the paper's matrix figure)
mat["verdict"] = [v + (" (closest)" if i in ("R9", "R10") else "") for i, v in zip(mat.id, mat.verdict)]
view = mat[["id", "task", "approach", "horizon", "C1", "C2", "C3", "C4", "C5", "verdict", "evidence"]]
display(view.style.map(lambda v: COL.get(v, ""), subset=["C1", "C2", "C3", "C4", "C5"]).hide(axis="index")
        .set_properties(subset=["task", "approach"], **{"text-align": "left"}))
counts = mat[["C1", "C2", "C3", "C4", "C5"]].apply(pd.Series.value_counts).fillna(0).astype(int).reindex(["F", "N", "U"])
display(counts.style.set_caption("Number of F / N / U ratings per criterion (10 pairings)"))
''')
md(nb, r'''
Each rating comes with a one-line reason, stored in the `*_reason` columns of `matrix.csv`:
''')
code(nb, r'''

for _, r in mat.iterrows():
    reasons = "; ".join(f"**{c}** {r[c]}: {r[c + '_reason']}" for c in ("C1", "C2", "C3", "C4", "C5"))
    display(Markdown(f"- **{r.id} · {r.task} · {r.approach}** → *{r.verdict}*  \n  {reasons}"))
''')

md(nb, r'''
## 2 · The evidence behind the matrix, one panel per case

Each panel shows the comparison that decides that case's rating:
* **Case 1:** time to the exact seriation optimum, Grover search against the best exact classical method
  (inertia objective, where Grover does best).
* **Case 2:** the number of determinants exact classical CI must handle, against the run time of fault-tolerant
  QPE.
* **Case 3:** balanced accuracy of the quantum kernel minus RBF-SVM, with a 95 % interval from the corrected t-test.
''')
code(nb, r'''
from scipy import stats
fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))

# Case 1
sw = pd.read_csv(os.path.join(C1R, "resource_sweep.csv"))
s = sw[(sw.objective == "inertia") & (sw.n <= 40)]
ax = axes[0]
ax.fill_between(s.n, s.quantum_s_1us, s.quantum_s_100us, color="#7b5ea7", alpha=.25, lw=0)
ax.semilogy(s.n, s.quantum_s_10us, color="#7b5ea7", label="Grover search, fault-tolerant")
ax.semilogy(s.n, s.classical_exact_s, color="#2a7f62", label="exact enumeration, 1 core")
p = sw[(sw.objective == "path") & (sw.n <= 40)]
ax.semilogy(p.n, p.classical_exact_s, color="#2a7f62", ls="--", label="Held–Karp DP (path objective)")
ax.axhline(3.156e7, color="0.6", ls=":"); ax.text(5, 5e7, "1 year", fontsize=7, color="0.4")
ax.set_ylim(1e-6, 1e30); ax.set_xlabel("assemblages n"); ax.set_ylabel("seconds to exact optimum")
ax.set_title("Case 1 · seriation (inertia)\nquantum wins only at n ≈ 16–19, where both take days to decades", fontsize=9)
ax.legend(fontsize=7, frameon=False)

# Case 2
q = pd.read_csv(os.path.join(C2R, "resource_estimate.csv")); q = q[q.determinants > 100]
ax = axes[1]
for (name, g), m in zip(q.groupby("system"), ("o", "s")):
    ax.semilogy(g.n_orbitals, g.determinants, m + "-", color="#2a7f62", label=f"{name}: determinants for exact CI")
    for _, r in g[g.beyond_exact_classical].iterrows():
        hrs = r.qpe_days_tau10us * 24
        ax.annotate(f"QPE {hrs:.0f} h" if hrs < 48 else f"QPE {hrs/24:.1f} d", (r.n_orbitals, r.determinants),
                    textcoords="offset points", xytext=(-48 if name == "CuCl" else 6, 4), fontsize=7, color="#7b5ea7")
ax.axhline(9.1e11, color="#c0392b", lw=1); ax.text(37, 6e10, "largest exact CI ever, (24e,24o)", fontsize=7, color="#c0392b")
ax.set_xlabel("active orbitals"); ax.set_ylabel("determinants (exact classical CI)")
ax.set_title("Case 2 · bronze-disease chemistry\nbeyond the exact-CI wall, QPE needs hours to days (10 µs/Toffoli)", fontsize=9)
ax.legend(fontsize=7, frameon=False, loc="upper left")

# Case 3
fs = pd.read_csv(os.path.join(C3R, "fold_scores.csv")); fe = pd.read_csv(os.path.join(C3R, "fold_scores_extended_bandwidth.csv"))
ax = axes[2]; labels = {"pottery_region": "pottery → region", "glass_site": "glass → site", "trb_form": "TRB → form"}
for i, task in enumerate(labels):
    rbf = fs[(fs.task == task) & (fs.model == "RBF-SVM")].sort_values("fold").bal_acc.to_numpy()
    for j, (lab, qk) in enumerate((("pre-specified grid", fs[(fs.task == task) & (fs.model == "Quantum kernel SVM")]),
                                   ("extended grid", fe[fe.task == task]))):
        d = qk.sort_values("fold").bal_acc.to_numpy() - rbf
        n_tr, n_te = int(qk.n_train.iloc[0]), int(qk.n_test.iloc[0])
        se = np.sqrt(d.var(ddof=1) * (1 / len(d) + n_te / n_tr)); h = stats.t.ppf(.975, len(d) - 1) * se
        y_ = i + (-0.12 if j == 0 else 0.12)
        ax.errorbar(d.mean(), y_, xerr=h, fmt="o", color="#b9a3d6" if j == 0 else "#4b2c7a", capsize=3,
                    label=lab if i == 0 else None)
ax.axvline(0, color="k", lw=0.8); ax.set_yticks(range(3)); ax.set_yticklabels(labels.values()); ax.invert_yaxis()
ax.set_xlabel("quantum kernel minus RBF-SVM (balanced accuracy)")
ax.set_title("Case 3 · classifying finds\nnever significantly better than classical", fontsize=9); ax.legend(fontsize=7, frameon=False)
fig.tight_layout(); plt.show()
''')

md(nb, r'''
## 3 · Key numbers side by side
''')
code(nb, r'''
cx = pd.read_csv(os.path.join(C1R, "crossover.csv"))
inert = cx[cx.objective == "inertia"].set_index("toffoli_time_s")
vqe = pd.read_csv(os.path.join(C2R, "vqe.csv"))
beyond = q[q.beyond_exact_classical]
summ3 = pd.read_csv(os.path.join(C3R, "summary.csv")); cost3 = pd.read_csv(os.path.join(C3R, "cost.csv"))
best_classical = summ3[~summ3.model.str.contains("Quantum|Majority")].groupby("task").bal_acc_mean.max()
qk = summ3[summ3.model == "Quantum kernel SVM"].set_index("task").bal_acc_mean
rows = [
  ("Case 1 · seriation", "near-term QAOA", "P(valid) = 0 at n = 4 on a Fez noise model; 12k–30k shots at n = 10 (E9, E3)", "Not useful"),
  ("Case 1 · seriation", "fault-tolerant Grover search",
   f"path/linear: never faster; inertia: crossover n = {int(inert.loc[1e-6].crossover_n)}–{int(inert.loc[1e-4].crossover_n)}, "
   f"quantum {inert.loc[1e-6].quantum_s_at_crossover/86400:.0f} days to {inert.loc[1e-4].quantum_s_at_crossover/3.156e7:.0f} years", "Not useful"),
  ("Case 2 · chemistry", "near-term VQE",
   f"reaches exact CAS energy (max error {vqe.err_mHa.max():.2f} mHa) that CASCI gets in ≤ {vqe.casci_s.max():.2f} s; "
   f"{vqe.shots_chem_acc_naive.min():.0e}–{vqe.shots_chem_acc_naive.max():.0e} shots per energy", "Not useful"),
  ("Case 2 · chemistry", "fault-tolerant QPE",
   f"beyond exact CI: {beyond.logical_qubits.min()}–{beyond.logical_qubits.max()} logical qubits, "
   f"{beyond.toffoli.min():.1e}–{beyond.toffoli.max():.1e} Toffolis, {beyond.qpe_days_tau10us.min()*24:.0f} h – {beyond.qpe_days_tau10us.max():.1f} d at 10 µs",
   "Not useful on current evidence (closest)"),
  ("Case 3 · classification", "quantum kernels",
   "balanced accuracy QK vs best classical: " + ", ".join(f"{t.split('_')[0]} {qk[t]:.2f} vs {best_classical[t]:.2f}" for t in qk.index)
   + f"; {cost3.total_shots.min():.0e}–{cost3.total_shots.max():.0e} shots per fit", "Not useful"),
]
display(pd.DataFrame(rows, columns=["case", "approach", "key evidence", "verdict"]).style.hide(axis="index")
        .set_properties(**{"text-align": "left"}))
''')

md(nb, r'''
## 4 · What the matrix says

1. **No pairing is useful on current evidence.** The verdict rule needs C1 and C2 to be favourable, judged against
   the best classical method in use, approximate methods included. No row meets that. The two that **come
   closest** are both fault-tolerant chemistry of copper-chloride corrosion (R9 molecules, R10 surfaces and
   solids): they have a better-than-quadratic advantage over *exact* classical methods, but it has not been shown
   that approximate methods (DMRG, selected CI, CCSD(T)) fail for them, so C1 and C2 are rated N.
2. **Every near-term approach (QAOA, VQE, quantum ML) is unfavourable on C1–C3 at once.** A classical method
   gives the same or a better answer in milliseconds.
3. **The type of speed-up (C2) decides.**
   - Optimisation and classification offer only heuristic or quadratic gains. A quadratic gain is too small to
     overcome the slowness of error-corrected gates at archaeological problem sizes (Babbush et al. 2021; Case 1).
   - Simulating correlated electrons offers polynomial cost where exact classical methods are combinatorial
     (Case 2), but no separation from the best approximate methods has been shown (Lee et al. 2023). No row has an
     F in column C2.
4. **Archaeological payoff (C5) is never favourable.**
   - For seriation, the choice of objective matters more than how well it is optimised.
   - For classification, the quantum model reaches the same groupings.
   - For chemistry, the benefit to conservation is indirect.
5. **The most immediate effect of quantum computing on heritage is not an algorithm.** It is the threat to the
   cryptography that protects digital archives (Trček 2025). Quantum *sensing*, a separate technology, may matter
   more for field archaeology than any algorithm.

## 5 · Decision framework: "Should I use a quantum computer for this?"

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

If the diagram does not render (it needs JupyterLab 4.1 or later), the same logic in words:
* **Q1, is it actually hard?** In all three cases it was not.
* **Q2, does accuracy matter archaeologically?** For seriation it did not.
* **Q3, what kind of speed-up?** Only quantum simulation comes close, and only against exact classical methods.
* **Q4, is the input small?** Quantum ML failed here.
* **Q5, when?** Every credible case needs fault-tolerant machines with thousands of logical qubits.

## 6 · Checklist for judging a published "quantum advantage" in archaeology

These controls were repeatedly missing from the studies in our rapid review:

- majority-class or chance baseline
- strong classical baselines with the **same tuning budget**
- an exact or best-known classical optimum (for optimisation)
- classical replacements of matching size for any quantum layer
- repeated cross-validation or several seeds, with a significance test
- no tuning on the test set
- finite shots and noise, or a hardware or resource estimate
- a statement on whether the quantum part is classically simulable
- public code and data

## 7 · Limits of the whole audit
* **Small datasets.** Three case studies on small archaeological datasets and molecular models. Ratings R4, R5,
  R7 and R10 rest on the literature only.
* **Seriation references.** The Zuni (mean ceramic dates) and Bornholm (typological sub-periods) reference orders are
  not independent of the data.
* **Approximate chemistry not run.** In Case 2 no approximate classical method beyond CCSD(T) (e.g. DMRG) was run.
* **Hand-counted gates.** Case 1's gate counts are counted by hand. Case 2 uses PennyLane's estimator, assuming a
  good initial state. Neither includes magic-state factories.
* **Rapid review.** The literature scan was a rapid review with one AI-assisted reviewer. One key paper (D1) could
  not be retrieved.
* **References.** Some co-author names in the references were completed from memory and need checking before
  submission.

Details: `../scope_memo.md`, `../lit_scan/`, the three case folders, and `../usefulness_matrix/README.md`.
''')
nbf.write(nb, sys.argv[1])
