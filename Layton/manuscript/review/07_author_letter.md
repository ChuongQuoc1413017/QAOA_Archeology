# Review Letter

The letter check did not run, because its script is not included in this installation; the decision package (06_editorial_decision.md) is the record.

## Decision

Major revision. The panel finds the audit timely and the usefulness framework, flowchart and checklist valuable, and the negative verdicts for near-term methods are well supported. Revision is needed because the one positive verdict (fault-tolerant chemistry) does not follow the paper's own rating rule, the main archaeological claim of Case 1 is shown on only two of six datasets with reference orders, and the Case 3 claim that the quantum kernel matches classical models rests on non-significant tests without intervals.

## Strengths

- The criteria C1–C5, the fixed verdict rule and the count of how many rating changes would move each verdict form a reusable tool for archaeologists.
- The paper states which modelling choices favour the quantum side, which makes its negative results more credible.
- The Case 3 evaluation is sound: the same nested, repeated cross-validation for every model, balanced accuracy, a corrected test and a sensitivity run that the paper reports even though it weakens one of its own findings.
- The Zuni comparison shows convincingly that a certified optimum can give a worse chronology than correspondence analysis, and the Nelson counter-case is reported honestly.
- The near-term chemistry verdict is well supported, and the paper is frank that better energies would not change what a conservator does.

## Required Changes

Consistency of the chemistry verdict

1. [Table 1; §4.3; Fig. 2 chemistry row; abstract; §6] C1 and C2 are rated favourable for chemistry by comparing phase estimation only with exact CI, but Table 1 requires that approximate methods also fail, and §4.3 says they remain strong competitors. Either add evidence that DMRG or selected CI fail at the active spaces studied, or lower C1 and C2 and revise the verdict, abstract, §5.1, §5.2 and conclusion.
2. [§3.3; §4.3] Gas-phase stretching of the CuCl bond is not a step in bronze disease. Replace the scan with chemically relevant steps, or state that it is only a general test of multireference character.
3. [§3.3] Add the computational details for Case 2: basis set, geometries, spin states, how each active space was chosen and how many electrons it holds.

Evidence for the main claims

4. [§3.2; §4.2] Report seriation accuracy for all six datasets that have a reference order, for every method, and state how each reference order was built and whether any is derived from the frequencies being seriated.
5. [§3.4; §4.4] Give confidence intervals for every paired difference in Case 3, set a smallest difference that would matter, and state the parity claim as equivalence or non-superiority.
6. [§3.1; §4.1; Online Resource 1] Give exact counts for each screening stage and check the AI-assisted title screening, for example by re-screening a random sample by hand.

Scope of the conclusions

7. [Abstract; §6] Limit the conclusion to the tasks and algorithm families examined, and correct the statement that classical methods solve real instances in milliseconds, since §4.2 reports up to seconds and minutes.

## Suggested Changes

8. [§1; §3.2] Place the audit within earlier evaluations of computational methods in archaeology, and cite the sources for spectral seriation, optimal leaf ordering, Hubert's criterion and seriation software.
9. [§4–§5] Turn most result and discussion lists into argued paragraphs.
10. [§4.2–§4.4] Move secondary numbers such as shot counts, gate counts and physical-qubit counts to the Online Resources.
11. [§3.4; §4.4] Name one primary comparison per task in Case 3 and apply a Holm correction to it.
12. [§4.2] The 60 s for the hybrid search appears to be simulator time; give a hardware-time estimate or remove the comparison.
13. [§3.2; §4.2] State the QAOA depth, mixer and transpilation used on the noise model, and whether shallower or error-mitigated circuits were tried.
14. [§3.2; Fig. 1a] Describe how classical run times were extrapolated and show that the crossover does not depend on the fit.
15. [Fig. 2; §5.1] Give the reason for the C5 rating of every row, and align the Bayesian chronology rating with the argument in §5.2.
16. [§5.1] Ask an independent rater to score the matrix without seeing the verdicts and report the agreement.
17. [§5.3] Say how funders, heritage agencies and conservators can use the flowchart and checklist.
18. [Fig. 2 chemistry row; §6] Restrict the chemistry verdict to copper-chloride corrosion, or support the extension to pigments.
19. [§5.3; Fig. 3] Make the text and Fig. 3 agree on whether question 5 is a pass/fail step.
20. [§5.3; §5.4] Acknowledge that C1 makes negative verdicts likely at archaeological sizes, and name problem types whose sizes may grow.

## Questions for the Authors

- Who is the main reader: archaeologists judging new claims, or quantum researchers choosing applications?
- What result from DMRG or selected CI would you accept as showing that approximate methods fail for these copper chloride systems?
- What gain in balanced accuracy would change an archaeological classification, and do your intervals rule it out?
- How was the Zuni reference order built, and do the four datasets not shown follow the Zuni or the Nelson pattern?
- Which bronze-disease step do you expect to be strongly correlated near equilibrium geometry?
- How did the AI-assisted screening work, and is its configuration in Online Resource 1?

## Appendix

### How This Review Was Run

Five AI-simulated reviewer roles ran: a journal-fit reviewer, a methodology reviewer, an archaeology domain reviewer, a conservation-chemistry reviewer and a Devil's Advocate, followed by an editorial synthesis. All of them ran on one model in one session, one after another, so later reviewers could see earlier reports; their agreement is weak corroboration, not independent votes. The same assistant had edited this manuscript's figures and text earlier in the session. This letter is for reading; a re-review or the revision coach uses the decision package, not this letter.

### Limits of This Review

This review is AI-simulated and has not been calibrated against human reviewers. Online Resources 1–6 were not read, and the reference entries were checked only for matching citation keys. No target journal was confirmed, so journal fit was judged for the field in general.

### Reviewer Summaries

- Journal-fit reviewer: the framework is the lasting contribution; the headline should not rest on the chemistry exception, and the text reads like a report.
- Methodology reviewer: a sound protocol, but parity needs intervals, chemistry is compared only with exact CI, and the AI screening needs a check.
- Domain reviewer: the archaeological payoff argument is valuable but needs all six referenced datasets and a description of the reference orders.
- Conservation-chemistry reviewer: the near-term verdict is sound; the bond-stretch scan does not match bronze disease, and computational details and a DMRG comparison are missing.
- Devil's Advocate: the positive verdict breaks the paper's own rule; the conclusion generalises too far; one author rated every pairing.

### Advisory Checks

- Acronym check: did not run, because its script is not included in this installation.
- Suggested-reference check: did not run, because its script is not included in this installation.
- Reviewer claim check: did not run as specified; a simpler check matched every quoted passage in the reports against the manuscript, and one unmatched quote was replaced before synthesis.

### Item Map

| Item | Record ref |
|------|------------|
| 1 | R1 |
| 2 | R2 |
| 3 | R5 |
| 4 | R3 |
| 5 | R4 |
| 6 | R7 |
| 7 | R6 |
| 8 | S1 |
| 9 | S2 |
| 10 | S3 |
| 11 | S4 |
| 12 | S5 |
| 13 | S6 |
| 14 | S7 |
| 15 | S8 |
| 16 | S9 |
| 17 | S10 |
| 18 | S11 |
| 19 | S12 |
| 20 | S13 |
