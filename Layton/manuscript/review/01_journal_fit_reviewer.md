# Peer Review Report — Journal-Fit Reviewer (source ID: EIC)

## Manuscript Information
- **Title**: How useful are quantum algorithms for archaeology? A usefulness audit with three case studies
- **Review Date**: 2026-12-02
- **Review Round**: Round 1

## Reviewer Information
- **Role**: Journal-Fit Reviewer
- **Identity**: Senior archaeological-science scholar with editorial experience handling evaluative papers on computational methods in archaeology; field-general (no target venue confirmed).
- **Review Focus**: Whether the question and contributions are clear to non-quantum archaeologists, how the audit is positioned against earlier critical evaluations of computational methods, and whether the scope suits one research article.

## Overall Assessment
- **Recommendation**: Major Revision
- **Confidence**: 4 — core expertise in archaeological computing and editorial assessment; quantum resource estimation is adjacent.

### Summary Assessment
The manuscript asks whether quantum algorithms could ever beat classical methods on archaeological problems. It combines a rapid review of eight applied studies, three computational case studies (seriation, bronze-disease chemistry, artefact classification) and a criteria-based usefulness matrix, and it closes with a flowchart and a reporting checklist. The question is timely: the review shows that seven of eight applied studies date from 2025–2026, and none has a controlled comparison. The paper is clearly written for archaeologists, states its research question explicitly, and treats null results as findings. The criteria (C1–C5) and the verdict rule are a reusable tool and are the paper's most durable contribution. My main concerns are positioning and proportion. The paper's one positive verdict (fault-tolerant chemistry) is the part least connected to archaeological practice, yet it carries the headline. The text also relies heavily on bullet lists, which makes the argument read as a report rather than a discussion. The connection to earlier critical evaluations of computational methods in archaeology is brief. These are repairable, so I recommend major revision.

## Strengths

### S1: A reusable evaluation framework with an explicit verdict rule
Table 1 and the three-step verdict rule turn "is it useful?" into separate, checkable questions, and the robustness count (how many one-level rating changes move a verdict) lets readers test their own disagreement.
**Evidence Anchor**: `text: §2.2 "A pairing can be useful only if C1 and C2 are both favourable."`

### S2: Null results reported as findings, with stated bias towards the quantum side
The audit states which modelling choices favour the quantum side, which makes its negative conclusions more credible than a typical benchmark.
**Evidence Anchor**: `text: §3.2 "Several choices favour the quantum side, so a ``no advantage'' result is robust"`

### S3: Practical outputs for the readership
The flowchart (Fig. 3) and the ten-item checklist (Box 1) give editors and reviewers of future quantum-heritage papers concrete controls to ask for.
**Evidence Anchor**: `figure: Fig. 3 and Box 1 — five-question flowchart and ten-item checklist`

## Weaknesses

### W1: Positioning against earlier critical evaluations of computational methods is thin
**Problem**: The introduction gives one paragraph to the history of critical testing of computational methods in archaeology and cites three works. It does not engage with earlier evaluative literature on seriation algorithms or on machine learning in archaeometry, which is the paper's closest precedent.
**Evidence Anchor**: `text: §1 "Archaeology has been here before."`
**Why it matters**: The paper's novelty rests partly on being "the first" audit of its kind; readers will want to see how it extends existing method-evaluation practice, not only quantum-computing critiques.
**Suggestion**: Expand §1 by a paragraph that situates the audit in archaeological method-evaluation literature (seriation algorithm comparisons, critiques of ML in archaeometry, reproducibility work) and states what the usefulness criteria add.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W2: The headline positive verdict sits where archaeological payoff is weakest
**Problem**: The abstract and conclusion foreground fault-tolerant chemistry as the one surviving case, but §5.3 concludes that better energies would not change what a conservator does.
**Evidence Anchor**: `text: §5.3 "A better molecular energy would therefore inform an understanding of mechanisms, not change what a conservator does."`
**Why it matters**: For an archaeological readership, the message "the only useful case has indirect payoff" needs to be framed so it is not read as an endorsement of quantum chemistry for conservation.
**Suggestion**: Reframe the abstract and conclusion so that the main result is the negative finding for archaeological tasks, with the chemistry case presented as a conditional, indirect exception; state its C5 rating next to the verdict.
**Severity**: Major
**Confidence**: 4 — core expertise in readership expectations

### W3: Bullet-list presentation fragments the argument
**Problem**: Results and Discussion are presented largely as bullet lists (for example the Case 1 and Case 2 results, the matrix discussion and the limitations), which reads as a technical report.
**Evidence Anchor**: `text: §5.2 "Quadratic speed-ups do not survive error correction at archaeological sizes."` (followed by a three-item list; the pattern repeats in §4.2, §4.3, §5.1, §5.4)
**Why it matters**: Archaeological method journals expect argued prose; lists hide the logical links between findings and claims.
**Suggestion**: Convert most result and discussion lists into short argued paragraphs; keep lists only for the criteria, verdict rule, flowchart questions and Box 1.
**Severity**: Minor
**Confidence**: 4 — editorial experience

### W4: Scope is broad for one article; some detail could move to the supplement
**Problem**: The paper carries a review, three case studies, a ten-row matrix, a flowchart and a checklist. Some case detail (shot counts, gate counts, sensitivity runs) is reported at a level that supplementary material would serve better.
**Evidence Anchor**: `text: §4.2 "But reaching the optimum with 99 \% confidence at n = 10 (Nelson) needed 12,180--29,693 shots"`
**Why it matters**: Length is close to typical article limits; space is better spent on the archaeological interpretation that reviewers in the field will look for.
**Suggestion**: Move secondary numbers (shot counts, two-qubit gate counts, physical-qubit counts) to Online Resources 2–4 and use the space for W1 and for the archaeological discussion of each case.
**Severity**: Minor
**Confidence**: 3 — depends on the final venue's length rules

## Detailed Comments
- **Title & Abstract**: Title is clear. The abstract is 234 words and complete; its order (Case 1, Case 3, Case 2) differs from the paper's order, which is deliberate for emphasis but may confuse readers. Consider stating the order rationale or keeping 1–2–3.
- **Introduction**: The research question and four sub-questions are explicit. See W1.
- **Discussion**: The robustness analysis of ratings (§5.1) is valuable; consider reporting it as a small table.
- **Conclusion**: The claim that classical methods solve real instances "in milliseconds" is stronger than §4.2, which reports up to 2 s and minutes for certified optima (see other reviewers).

## Questions for Authors
1. Who is the intended primary reader: archaeologists judging new quantum claims, or quantum researchers choosing archaeological applications? The flowchart and Box 1 suggest the former; the resource estimates suggest the latter.
2. Would you be willing to present the chemistry case as an exception with indirect payoff in the abstract, rather than as the single positive result?

## Minor Issues
- Undefined study codes "D2–D4, D6" in §3.1 Screening; Table 2 does not show these codes.
- "Of about 420 records" (§4.1): give exact counts.

## Criterion-Bound Judgements
Calibration status: `NOT_CALIBRATED`

| Dimension | Judgement | Evidence anchor(s) | Rationale | Decision bearing? |
|---|---|---|---|---|
| Originality | MEETS | §1, Table 2 | First audit of its kind for this field; framework is new | No |
| Significance & Impact | PARTLY_MEETS | §5.3, §6 | Useful guidance; headline positive case has indirect payoff | Yes (W2) |
| Argument Coherence | PARTLY_MEETS | §5, §6 | Lists fragment the reasoning; positive verdict framing | Yes (W2) |
| Writing Quality | PARTLY_MEETS | §4–§5 | Clear sentences, report-like structure | No |
| Literature Integration | PARTLY_MEETS | §1 | Thin positioning in archaeological method evaluation | No |
| Methodological Rigor | NOT_ASSESSED | — | Left to Reviewer 1 | — |
| Evidence Sufficiency | NOT_ASSESSED | — | Left to Reviewers 1–3 | — |
