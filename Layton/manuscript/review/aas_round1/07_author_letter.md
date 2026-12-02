# Review Letter

The letter check did not run; the decision package (06_editorial_decision.md) is the record.

## Decision

Minor revision. The reviewers found the quantum verdicts sound, the classical baselines strong and the methods fair, and none found an error that overturns a conclusion. Two points need rewriting before submission to *Archaeological and Anthropological Sciences*. First, the claim about archaeological validity in the seriation case rests on one dataset. Second, the scope is narrower than the title and the journal's readership imply.

## Strengths

- The cases use published archaeological data and compare the quantum methods with the classical methods archaeologists actually use.
- The paper states where its choices favour the quantum side, and Case 3 uses equal nested tuning, repeated cross-validation and corrected tests.
- The chemistry verdict follows the evidence actually obtained, including the selected-CI run that did not converge.
- Separating reference orders that are independent of the counts from those built from them is a control most seriation comparisons lack.
- The flowchart and the Box 1 checklist give editors, referees, funders and agencies something they can apply.

## Required Changes

**Archaeological validity in Case 1**

1. [Abstract; §4.2, second paragraph; Table 3] Optima differ from CA on only one independently dated dataset (Nelson); Compiègne and Boves tie. Restate the result as two ties and one gain, and either show which Nelson levels move or drop the sentence about merging or splitting ceramic phases.
2. [Title; §1, third paragraph] The paper says all three levels of evaluation are tested, but only Case 1 checks results against independent archaeological evidence. Say which case addresses which level, and align the title or that sentence.
3. [§3.2; Table 3] Merzbach has a reference order but is placed in neither group. State its status and that it is left out of the group means.

**Scope and claims**

4. [§5.1 or §5.5; Fig. 2 caption] Add a paragraph on anthropological-sciences problems (ancient DNA, isotope mixing models, large radiocarbon or Bayesian chronologies), saying whether classical difficulty changes there, and give the rule by which the ten pairings were chosen.
5. [Abstract; §4.2] Certification up to about 22 assemblages holds for the path and linear objectives only; for inertia the repository certifies optima only up to n = 12. Say so.

## Suggested Changes

6. [§4.4; Limitations] The statements that a gain of 0.05 or more is excluded come from two-sided 95% intervals. Report one-sided non-superiority bounds and say whether they are adjusted for multiplicity.
7. [§3.2] Describe the noiseless QAOA depth (up to 4) and the exact simulation in the permutation subspace, so readers do not assume depth 1 throughout.
8. [§5.1; Limitations] Say that the usefulness matrix was rated by one person, or add a blind second rating.
9. [§4.2; Table 4 caption] Present the Grover crossover as an optimistic lower bound, since the classical exact baseline for inertia is plain enumeration.
10. [§3.4] Use or justify log-ratio (clr) transforms for the compositional data, and cite the compositional-data literature.
11. [§5.3] Soften the claim that computation would not change what a conservator does: better models could inform storage humidity thresholds or inhibitor choice indirectly.
12. [§5.3; Fig. 3] Say who should carry out the resource estimate that the flowchart's last step asks for, mark which checklist items a non-specialist can verify, and add a sentence on opportunity cost for heritage budgets.
13. [§4.4] Note that on TRB form the quantum kernel is nominally worse than the RBF-SVM and logistic regression before correction, not only not better.
14. [main.tex line 1; §5.3–5.4] Remove the template comment naming the previous journal, bring the archaeometric guidance forward and shorten the general lessons.

## Questions for the Authors

- Does the verdict extend to ancient-DNA and isotope inference, where datasets are larger?
- Which Nelson levels change position between CA and the path optimum, and would a phase assignment change?
- Do the Case 3 scores change with a clr transform?
- What is the largest inertia instance a branch-and-bound or MIP solver certifies in an hour?
- How many shots were used in the 16-qubit noise-model runs, and would readout correction change the result?
- What specific conservation decision would a chemically accurate [CuCl4]2− energy inform?

## Appendix

### How This Review Was Run

Five AI-simulated reviewer roles ran: a Journal-Fit Reviewer, three peer reviewers (methodology, computational archaeology, conservation science) and a Devil's Advocate. An editorial synthesis followed. All roles ran in one session on one model, one after another, so later roles could see earlier reports; their agreement is not independent corroboration. This letter is for reading; a re-review or revision coaching uses the decision package, not this letter.

### Limits of This Review

This review is AI-simulated and has not been calibrated against human reviewers. The whole manuscript was read, including the tables and the three figures. The online resources were consulted only where a claim depended on them, and the repository's result tables and QAOA code were checked by hand. No journal criteria document for the journal was supplied, so fit was judged from general editorial expertise.

### Reviewer Summaries

- Journal-Fit Reviewer (minor revision): a good fit and a useful contribution; widen the scope to the anthropological sciences and align the title with what the cases test.
- Methodology (minor revision): the tests are fair and the accounting is transparent; tighten the certification, equivalence and QAOA-depth statements.
- Computational archaeology (major revision): the reference-dependence point is valuable, but the archaeological-validity claim rests on one dataset; Merzbach and the compositional transform need attention.
- Conservation science (minor revision): the chemistry is sound; the conservation claim is too strong, and the guidance leaves the cost of its last step unassigned.
- Devil's Advocate (no critical issue): the negative verdict follows largely from choosing small, routine problems; scope and the selection of the ten pairings need a rule.

### Advisory Checks

- Acronym check: did not run (script not installed).
- Suggested-reference check: did not run (script not installed); verify the suggested compositional-data and Bayesian seriation references before citing them.
- Reviewer claim check: did not run (script not installed).

### Item Map

| Item | Record ref |
|------|------------|
| 1 | R1 |
| 2 | R2 |
| 3 | R5 |
| 4 | R3 |
| 5 | R4 |
| 6 | S1 |
| 7 | S2 |
| 8 | S3 |
| 9 | S4 |
| 10 | S5 |
| 11 | S6 |
| 12 | S7 |
| 13 | S8 |
| 14 | S9 |
