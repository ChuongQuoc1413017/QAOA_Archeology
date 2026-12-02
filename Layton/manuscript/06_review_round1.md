# Phase 6 · Simulated peer review, round 1

*2026-12-02 · Manuscript: 04_draft_v1.md (after the Phase 5a corrections) · Reviewer stance: a JAMT referee with
expertise in quantitative archaeology and computational method evaluation · Review-target binding:
`criteria_binding_unavailable` (no JAMT review form was supplied)*

| Item | Value |
|---|---|
| Round | 1 of at most 2 |
| Verdict | **Minor revision** |
| Calibration status | Uncalibrated: a single simulated reviewer, not a measured panel |

## 1. Overall impression

This is a timely and unusually well-controlled assessment of a topic in which hype is outrunning evidence. It suits
JAMT, because it judges a family of methods rather than reporting a single application. The three cases are well
chosen, with one per algorithm family, and each uses strong classical baselines. The authors state where their
choices favour the quantum side, which strengthens the negative results. The main weakness is that the synthesis, the
usefulness matrix, rests on the author's own ratings, and the paper does not yet show how robust its verdicts are to
those ratings. The paper also engages too little with archaeology's own literature on how new computational methods
are adopted and evaluated, which is the context a JAMT reader will expect.

## 2. Criterion-bound judgements

| Dimension | Judgement |
|---|---|
| Originality | Strong. No comparable audit for archaeology exists; Case 1 has no precedent in the literature. |
| Methodological rigour | Good for the cases (nested CV, corrected tests, exact optima, explicit cost models). Weaker for the review (one reviewer, two databases) and the matrix (one rater). |
| Evidence sufficiency | Sufficient for the near-term verdicts. The fault-tolerant verdicts rest on cost models, which is appropriate given the state of hardware. |
| Argument coherence | Clear: the claims, the criteria and the verdict rule line up. |
| Writing quality | Clear and accessible to non-physicists. A few overstatements need softening. |

## 3. Strengths

1. The verdict rule is explicit and applied mechanically, so readers can re-rate.
2. Every case is made fair to the quantum side: the threshold is assumed known, factories are ignored, and the
   extended bandwidth grid gives the quantum kernel extra tuning.
3. The C5 criterion (archaeological payoff), together with the Zuni result that exact optima do worse than CA, is a
   genuinely archaeological contribution that a computer-science audit would miss.
4. The checklist (Box 1) is practical and grounded in the appraisal.

## 4. Issues

### Critical
None.

### Major
- **M1. The robustness of the matrix verdicts is not shown.** The ratings are the author's own, from a single rater.
  → Add a sensitivity analysis: how many one-level rating changes would be needed to move each verdict? Report it in
  §5.1.
- **M2. Engagement with archaeological method theory is thin.** The introduction says archaeology "has been here
  before", but cites nothing on how archaeology has received earlier computational methods, such as machine learning
  or reproducibility debates in computational archaeology. → Add a short paragraph with 2–3 references from
  archaeology itself.
- **M3. The C5 rating for chemistry is abstract.** "Indirect payoff" is asserted, but the paper does not say which
  conservation question a better energy could answer. → Name one or two concrete questions (for example, relative
  stability of nantokite against the hydroxychlorides under museum humidity, or inhibitor binding to copper(I)
  chloride surfaces) and say why experiment, not computation, currently limits the answer.

### Minor
- **m1.** §3.2 says the datasets come from "four continents". The nine datasets listed come from North America,
  Europe and the Levant, which is three. Check this.
- **m2.** "The first review" (§1) should be softened to "to our knowledge, the first", given the limited search.
- **m3.** In §4.2, "No method of any kind beat CA" overstates the result: it holds for the nine methods tested.
- **m4.** In §4.2, the inertia crossover is measured against enumeration, the weakest exact method. The caveat is in
  the Methods but should be repeated beside the result.
- **m5.** Data availability: JAMT readers will expect a repository with a persistent identifier at submission, not on
  acceptance. → Deposit the material (for example on Zenodo) and cite its DOI.
- **m6.** The ten pairings are not justified as a set. Say briefly why these ten: they cover every pairing found in
  the review, plus the ones the cases test.

### Suggestions
- **s1.** Readers may ask about quantum annealing hardware for seriation, which is not the same as QAOA. One sentence
  in §2.1 or §5.2 saying the same C1/C2 argument applies would pre-empt this.

## 5. Cross-section checks

- The numbers in the abstract match the Results (8 studies, 7 from 2025–26; 1,400–5,100 logical qubits). Pass.
- Every figure and table is referred to in the text. Pass.
- The verdicts in §5.1 match Table 1's rule and the matrix. Pass.
- Each case appears consistently across Methods, Results and Discussion. Pass.

## 6. Revision instructions

Address M1–M3 and m1–m6. s1 is optional. One revision round should suffice.

## 7. Reviewer confidence

High on Cases 1 and 3 and on the review method. Moderate on Case 2's chemistry: the active-space choices and the
double-factorisation estimates follow published practice, but a computational chemist should check them.

## 8. Author response and changes (draft v2: 07_draft_v2.md)

| Issue | Change made |
|---|---|
| M1 | Added a robustness paragraph to §5.1. No negative verdict changes with one changed rating; R3 needs 2 changes, R5 needs 3 and the others need 4; the positive verdicts drop with 1 change. |
| M2 | Added a paragraph to §1 citing Bickler 2021, Huggett 2015 and Marwick 2017 (all verified on Crossref). |
| M3 | §5.3 now names two conservation questions (phase stability under museum humidity; inhibitor binding) and explains why experiment currently answers them. |
| m1 | "four continents" changed to "North America, Europe and the Levant". |
| m2 | Changed to "to our knowledge, the first review". |
| m3 | Changed to "None of the nine methods tested beat CA". |
| m4 | The enumeration caveat now sits next to the inertia crossover in §4.2. |
| m5 | The data statement now points to a Zenodo DOI. **The author must create the deposit and fill in the DOI.** |
| m6 | §5.1 now says why these ten pairings were chosen. |
| s1 | §5.2 now has a sentence on quantum annealers. |

Main text is now 6,044 words, within the 6,500 budget. There are 62 references.

## 9. Round 2 re-review (verification)

Every Major and Minor item is addressed in 07_draft_v2.md, and the new text is consistent with the result files:
- the nine methods in E2;
- the counts from the matrix sensitivity analysis;
- the Crossref metadata for the three added references.

No new issues were found. **Verdict: Accept.** Remaining before submission:
- create the Zenodo deposit and add its DOI;
- check the 8 references marked ‡ against a library catalogue;
- have a computational chemist read Case 2;
- build the manuscript in the journal's LaTeX template (Phase 7).
