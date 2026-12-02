# Peer Review Report — Peer Reviewer 1 (Methodology)

## Manuscript Information
- **Title**: How useful are quantum algorithms for archaeology? A usefulness audit with three case studies
- **Review Date**: 2026-12-02
- **Review Round**: Round 1

## Reviewer Information
- **Role**: Peer Reviewer 1 (Methodology)
- **Identity**: Computational scientist specialising in benchmarking design and fault-tolerant quantum resource estimation, with experience in nested cross-validation and paired testing for small-sample classifier comparisons.
- **Review Focus**: The Grover and QPE cost models and the classical comparisons they are measured against; the Case 3 evaluation design and tests; reproducibility of the rapid review.

## Overall Assessment
- **Recommendation**: Major Revision
- **Confidence**: 4 — core expertise in resource estimation and ML evaluation; the archaeological interpretation is outside my expertise.

### Summary Assessment
The paper benchmarks three quantum algorithm families against classical baselines on archaeological problems and costs fault-tolerant versions with surface-code assumptions. The benchmarking is above the standard of the applied studies it reviews: nested repeated cross-validation, balanced accuracy, a corrected resampled t-test, finite-shot runs, a bandwidth sensitivity check and explicit assumptions that favour the quantum side. Three methodological problems need work. First, the Case 3 conclusion of "no advantage" rests on non-significant differences from small datasets; without confidence intervals or equivalence bounds, absence of significance is not evidence of parity, and the one significant result (p = 0.048) is uncorrected for the many comparisons made. Second, the Case 2 positive verdict compares QPE only with exact CI, while the paper's own rating rule requires approximate methods to fail too. Third, some timing comparisons mix simulator wall-clock with classical run time. The rapid review is honestly described but its AI-assisted single-reviewer screening has no reported validation. These issues are repairable with re-analysis of existing data, so I recommend major revision.

## Strengths

### S1: Evaluation protocol for Case 3 is sound and symmetric
All models are tuned with the same nested procedure and scored with balanced accuracy over 50 test folds, with a test that accounts for overlapping training sets.
**Evidence Anchor**: `text: §3.4 "All models were tuned with the same nested procedure: 5-fold cross-validation repeated 10 times"`

### S2: Fault-tolerant costing states assumptions and their direction
Iteration counts, oracle Toffoli counts, error rates, failure budget and Toffoli times are stated, and the bias of each simplification is declared.
**Evidence Anchor**: `text: §3.2 "the optimal threshold is assumed known, magic-state factories and routing are ignored, and the classical side uses simple solvers"`

### S3: Sensitivity checks that cut against the authors' own headline
The extended bandwidth grid removes the one significant TRB deficit, and the paper reports this rather than hiding it.
**Evidence Anchor**: `text: §4.4 "With the grid extended downwards, its TRB score rose to 0.857, no longer different from the RBF-SVM"`

## Weaknesses

### W1: "No advantage" in Case 3 inferred from non-significant tests without intervals or equivalence bounds
**Problem**: The paper reports p-values for differences (e.g. −0.014, p = 0.55) but no confidence intervals and no smallest effect of interest. With n = 48–118 and 50 correlated folds, the tests have low power, so non-significance cannot show that the quantum kernel is not better.
**Evidence Anchor**: `text: §4.4 "The quantum kernel was not significantly different on pottery ($-$0.014, p = 0.55) or glass ($-$0.016, p = 0.63)."`
**Why it matters**: The verdict "Not useful" for quantum kernels (Fig. 2, row 6) depends on this inference.
**Suggestion**: Report corrected-resampled confidence intervals for every paired difference, define a smallest difference of practical interest (e.g. 0.02–0.05 balanced accuracy), and state whether the intervals exclude a quantum advantage of that size (equivalence or non-superiority framing).
**Severity**: Major
**Confidence**: 5 — core expertise

### W2: Multiple comparisons in Case 3 are not controlled
**Problem**: Each task compares the quantum kernel with six classical models plus variants, across three tasks, but only selected p-values are reported and none is adjusted. The "significantly worse on TRB" result (p = 0.048) would not survive a Holm correction across the comparisons made.
**Evidence Anchor**: `text: §4.4 "It was significantly worse on TRB form ($-$0.117, p = 0.048)."`
**Why it matters**: The direction of the conclusion does not change, but the paper presents this result as a finding; Case 1 applies Holm correction, so the treatment is inconsistent.
**Suggestion**: Pre-specify the primary comparison (quantum kernel vs RBF-SVM per task), apply Holm correction to it, and report all other comparisons as secondary in Online Resource 4.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W3: Positive chemistry verdict measured against exact CI only, contrary to the paper's own C1/C2 rules
**Problem**: Table 1 rates C1 favourable only if "exact and approximate classical methods fail", and C2 favourable only for a super-quadratic speed-up "over the best classical method". The Case 2 comparison is with the largest exact CI calculation, and §4.3 itself says approximate methods "remain strong competitors".
**Evidence Anchor**: `text: §4.3 "It is an advantage over exact methods, however. Approximate classical methods such as CCSD(T), DMRG and selected configuration interaction remain strong competitors"`
**Why it matters**: The only positive verdict in the matrix (Fig. 2, row 9) depends on C1 = F and C2 = F; as written, the evidence supports N on both, which by the paper's rule gives "not useful on current evidence".
**Suggestion**: Either (a) add a comparison with an approximate method at the same active spaces (e.g. DMRG bond-dimension extrapolation or selected-CI estimates from the literature for comparable Cu–Cl systems) and show it fails, or (b) re-rate C1/C2 as N and revise the verdict and abstract accordingly.
**Severity**: Major
**Confidence**: 4 — core expertise in resource estimation; DMRG performance on these specific systems is adjacent

### W4: Simulator wall-clock time compared with classical run time
**Problem**: The hybrid QAOA neighbourhood search is reported as taking about 60 s versus 0.12 s for the classical version, without saying whether 60 s is simulator time or an estimate of hardware time.
**Evidence Anchor**: `text: §4.2 "But it took about 60 s, where the classical version of the same search took 0.12 s."`
**Why it matters**: Simulator time says nothing about quantum hardware time; the comparison can mislead in either direction.
**Suggestion**: Report shots × circuit duration on hardware as the quantum time (as done for Case 3 costs), or state that the 60 s is simulation time and drop it from the speed comparison.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W5: The NISQ noise-model test uses the least efficient encoding
**Problem**: The noise-model result (no valid orderings at n = 4) is reported for circuits with about 2,300 two-qubit gates on 16 qubits, i.e. the n² one-hot encoding. It is not stated whether the transpiled XY-mixer circuits, error mitigation or shallower depth were also tried.
**Evidence Anchor**: `text: §4.2 "On the IBM Fez noise model, the n = 4 circuits (16 qubits, about 2,300 two-qubit gates) returned no valid orderings at all."`
**Why it matters**: A critic can call this a strawman; the near-term verdict should rest on the best feasible configuration.
**Suggestion**: State the depth (p), the transpilation settings and the mixer used, and report the best configuration tried (including any error mitigation), or state that none improved validity.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W6: AI-assisted single-reviewer screening is not validated
**Problem**: The rapid review used one reviewer with AI-assisted screening; no check on the AI step (e.g. a second screener on a random sample, agreement statistic) is reported, and ~396 of ~420 records were excluded at title stage.
**Evidence Anchor**: `text: §4.1 "Of about 420 records retrieved, 24 were screened at abstract level."`
**Why it matters**: The claims "eight studies" and "two strands are empty" depend on the recall of screening.
**Suggestion**: Report exact counts per stage (a PRISMA-style flow in Online Resource 1), and re-screen a random 20% of title-excluded records manually, reporting the number of missed inclusions; add citation chasing from the eight included studies.
**Severity**: Major
**Confidence**: 4 — standard review methodology

### W7: Classical time extrapolations and their fits are not described
**Problem**: Classical solver times are extrapolated from measured runs (n ≤ 21–23 for DP, n ≤ 12 for enumeration) to n = 80, but the fitted model and its uncertainty are not described in the text.
**Evidence Anchor**: `figure: Fig. 1a — dashed classical lines beyond the measured dots`
**Why it matters**: The crossover n = 16–19 depends on the extrapolation of enumeration times from n ≤ 12.
**Suggestion**: State the functional form fitted (e.g. c·n!·n² for enumeration, c·2ⁿ·n² for DP), the fitted constants and the range; show that the crossover is insensitive to the fit.
**Severity**: Minor
**Confidence**: 5 — core expertise

## Questions for Authors
1. For Case 2, what bond dimension or selected-CI result would you accept as "approximate classical methods fail" for the CuCl and [CuCl₄]²⁻ active spaces?
2. In Case 3, what is the smallest gain in balanced accuracy that would change an archaeological classification, and do your intervals exclude it?
3. Was the AI screening step a classifier, an LLM prompt, or keyword ranking, and is its prompt or configuration in Online Resource 1?

## Minor Issues
- §3.2: "a 1 \% failure budget" — state whether this is per run or total.
- §4.3: report how the QPE target precision (chemical accuracy) feeds into the Toffoli count.
- Fig. 1c: state that the percentile intervals are over folds, not a confidence interval of the mean (the caption does, but the text does not).

## Criterion-Bound Judgements
Calibration status: `NOT_CALIBRATED`

| Dimension | Judgement | Evidence anchor(s) | Rationale | Decision bearing? |
|---|---|---|---|---|
| Methodological Rigor | PARTLY_MEETS | §3.2–§3.4 | Strong design; inference gaps (W1, W3, W6) | Yes |
| Evidence Sufficiency | PARTLY_MEETS | §4.3, §4.4 | Parity and positive-verdict claims under-evidenced | Yes |
| Argument Coherence | PARTLY_MEETS | Table 1 vs §4.3 | Rating rule and evidence disagree for chemistry | Yes (W3) |
| Originality | NOT_ASSESSED | — | Outside focus | — |
| Writing Quality | MEETS | §3 | Methods are clearly stated | No |
| Literature Integration | NOT_ASSESSED | — | Outside focus | — |
| Significance & Impact | NOT_ASSESSED | — | Outside focus | — |
