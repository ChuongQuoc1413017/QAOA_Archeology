# Peer Review Report

## Manuscript Information
- **Title**: How useful are quantum algorithms for archaeology? An empirical evaluation of computational advantage and archaeological validity in three case studies
- **Review Date**: 2026-12-03
- **Review Round**: Round 1 (AAS target)

## Reviewer Information

### Reviewer Role
Peer Reviewer 1 (Methodology)

### Reviewer Identity
Researcher in quantum algorithms and benchmarking methodology: fault-tolerant resource estimation and fair empirical comparison of quantum heuristics with classical baselines.

### Review Focus
Whether the quantum arms are fair tests, whether the resource accounting supports the crossover claims, and whether the statistics of Case 3 and the seriation subsets support the stated exclusions. I consulted the repository result tables (`case1_resource_estimate/results/classical_timings.csv`, `reference_groups.csv`, `case3_qml/results/tests.csv`) and `experiments/e3_qaoa.py`.

## Overall Assessment

### Recommendation
- [x] **Minor Revision**

### Confidence Score
4 — core expertise in resource estimation and benchmarking; quantum-chemistry details are adjacent.

### Summary Assessment
The paper benchmarks near-term and fault-tolerant quantum approaches against classical methods in three archaeological problems. Methodologically it is better than most quantum-application papers. The Grover accounting is explicit and errs toward the quantum side. The Case 3 comparison uses equal nested tuning, repeated CV, corrected resampled t-tests and a stated margin of practical interest. The chemistry verdict is properly hedged where the SCI benchmark did not converge. My concerns are about precision of claims rather than validity. The abstract's "certified exact optima for up to about 22 assemblages" holds for the path and linear objectives but not for inertia, which the repository certifies only to n = 12. The equivalence-style statements ("a gain of 0.05 or more is excluded") use unadjusted two-sided 95% intervals, not an equivalence procedure. The noiseless QAOA depth and the subspace simulation method are not described in the main text. The usefulness ratings are a single rater's judgements. None of these overturns a conclusion; all should be fixed.

## Strengths

### S1: Transparent fault-tolerant accounting with stated exclusions
Table 4 gives iterations, Toffoli counts, logical and physical qubits and times, and the caption says which overheads are excluded and that this favours the quantum side.
**Evidence Anchor**: `table: Table 4 caption — magic-state factories and routing are excluded, which favours the quantum side`

### S2: Equal tuning and corrected resampling tests in Case 3
All models share one nested procedure, scores are balanced accuracy, and the Nadeau–Bengio correction is applied, with Holm over the primary comparisons and seed/dimension sensitivity.
**Evidence Anchor**: `text: §3.4 "All models were tuned with the same nested procedure (5-fold cross-validation repeated 10 times, inner 3-fold search)"`

### S3: Chemistry verdict follows the evidence actually obtained
The paper reports SCI non-convergence for the largest space and downgrades the verdict to neutral rather than claiming a classical win.
**Evidence Anchor**: `text: §4.3 "an advantage over approximate methods is neither shown nor ruled out"`

## Weaknesses

### W1: "Certified exact optima up to about 22" does not hold for inertia
**Problem**: The abstract generalises certification across objectives, but the dynamic programmes exist only for path and linear; inertia is certified by enumeration, which the timing data reach only at n = 12 (`classical_timings.csv`: path to 21, linear to 23, inertia to 12).
**Evidence Anchor**: `text: Abstract "classical solvers certified exact optima for up to about 22 assemblages"`
**Why it matters**: Inertia is the objective for which Grover shows a crossover (Table 4), so the certification range matters exactly there.
**Suggestion**: Write "certified exact optima for up to about 22 assemblages for two objectives and 12 for the third", and state the inertia range in §4.2.
**Severity**: Minor
**Confidence**: 5 — checked against the repository

### W2: Exclusion statements use unadjusted 95% CIs rather than an equivalence test
**Problem**: "A quantum gain of 0.05 or more is excluded" is read off two-sided 95% intervals, while the primary test is Holm-corrected. A one-sided bound (or 90% CI, TOST) is the standard for non-superiority, and the family-wise adjustment should be stated consistently.
**Evidence Anchor**: `text: §4.4 "a quantum gain of 0.05 or more is excluded on pottery and TRB form"`
**Why it matters**: The exclusion claim is a headline result for Case 3; readers need to know which error rate it carries.
**Suggestion**: Report one-sided 95% upper bounds (non-superiority at margin 0.05), say whether they are multiplicity-adjusted, and use the same wording in the Limitations.
**Severity**: Minor
**Confidence**: 4 — core expertise: benchmark statistics

### W3: Noiseless QAOA depth and simulation method are not in the main text
**Problem**: The text gives p = 1 for the noise-model runs but not the noiseless depth or how 100-qubit (n = 10) circuits were simulated. The code (`experiments/e3_qaoa.py`) uses exact simulation in the permutation subspace with p up to 3–4.
**Evidence Anchor**: `text: §3.2 "Both ran in noiseless simulation and on the noise model of a 156-qubit IBM Heron device (depth $p = 1$"`
**Why it matters**: The "QAOA is a fair test" argument depends on depth; a reader may infer p = 1 throughout and dismiss the result as a strawman.
**Suggestion**: One sentence: noiseless XY-QAOA simulated exactly in the feasible permutation subspace for n ≤ 10, p ≤ 4 (≤ 3 at n = 10).
**Severity**: Minor
**Confidence**: 5 — checked against code

### W4: Usefulness ratings rest on a single rater with no reliability check
**Problem**: The C1–C5 ratings and verdicts in Fig. 2 are the author's; the robustness count (upgrades needed) addresses sensitivity, not agreement between raters.
**Evidence Anchor**: `text: §5.1 "Because the ratings are our own, we computed how many one-level upgrades each pairing would need"`
**Why it matters**: The matrix is the paper's synthesis; a second independent rating (even of a subset) is the usual safeguard.
**Suggestion**: Have a second rater with quantum expertise rate the ten pairings blind and report agreement, or state clearly in the Limitations that this is not done.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W5: Grover crossover compared with brute-force enumeration, not branch-and-bound
**Problem**: For inertia the classical exact baseline is enumeration (n!·n); branch-and-bound or MIP formulations of 2-SUM/QAP-type problems would certify larger n much faster. The paper says simple solvers favour the quantum side, but the crossover value (n = 18) is presented as a property of the problem.
**Evidence Anchor**: `table: Table 4 — classical time 4.1 years at n = 18 (single-core enumeration)`
**Why it matters**: A stronger exact baseline would move the crossover further and strengthen the verdict; stating it as a lower bound avoids misreading.
**Suggestion**: Call the crossover an optimistic lower bound for quantum, and cite or briefly test a branch-and-bound solver.
**Severity**: Minor
**Confidence**: 4

## Detailed Comments

### Methodology / Research Design
- Case 1: The penalty-weight sweep (0.02–2× the proven bound) is good practice. The noise-model result (no valid ordering at four assemblages) should say how many shots were taken.
- Case 2: QPE costs with double factorisation are standard; state the Toffoli time assumption in Fig. 1b's caption as in Table 4.
- Case 3: Note that the TRB difference against RBF-SVM is nominally significant (p = 0.048) and against logistic regression p = 0.008 (unadjusted, `tests.csv`) — i.e. the quantum kernel is worse, not merely not better, on TRB. Saying so is fairer to the reader than "never significantly better".

### Results / Findings
- Fig. 1c: show the extended-grid classical counterpart or note that classical models did not get extra tuning (the text says this; the figure does not).

### Conclusion
Conclusions follow from the evidence.

## Questions for Authors
1. How many shots were used for the 16-qubit noise-model runs, and would light error mitigation (e.g. readout correction) change "no valid ordering"?
2. For inertia, what is the largest n a branch-and-bound or MIP solver certifies in one hour?
3. Are the stated exclusions at the 0.05 margin multiplicity-adjusted?

## Minor Issues
- §4.2: "at least 3,600 times slower" — give the n and Toffoli time at which this minimum occurs.
- Table 4: "Physical qubits count data qubits only" — add "per logical qubit at distance d" for clarity.

## Criterion-Bound Judgements

Calibration status: `NOT_CALIBRATED`. Criteria binding: `criteria_binding_unavailable`.

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | quality_rubrics | NOT_ASSESSED | — | EIC remit | — | — |
| Methodological Rigor | quality_rubrics | MEETS | S1, S2; W3, W5 | Fair tests with disclosed bias | Chemistry adjacent | No |
| Evidence Sufficiency | quality_rubrics | PARTLY_MEETS | W1, W2 | Some claims broader than evidence | — | Yes (repairable) |
| Argument Coherence | quality_rubrics | MEETS | §4.3 | — | — | No |
| Writing Quality | quality_rubrics | MEETS | — | — | — | No |
| Literature Integration | quality_rubrics | NOT_ASSESSED | — | R2 remit | — | — |
| Significance & Impact | quality_rubrics | NOT_ASSESSED | — | — | — | — |

Unresolved decision-bearing criterion: evidence sufficiency for two specific claims (W1, W2); both repairable by rewording.
