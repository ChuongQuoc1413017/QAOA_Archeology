# Peer Review Report

## Manuscript Information
- **Title**: How useful are quantum algorithms for archaeology? An empirical evaluation of computational advantage and archaeological validity in three case studies
- **Manuscript ID**: not assigned (pre-submission)
- **Review Date**: 2026-12-03
- **Review Round**: Round 1 (AAS target)

## Reviewer Information

### Reviewer Role
Journal-Fit Reviewer (serialized ID: EIC)

### Reviewer Identity
Associate Editor of *Archaeological and Anthropological Sciences* handling archaeometry and quantitative-methods submissions; background in materials analysis and provenance.

### Review Focus
Whether the paper fits the AAS readership and the Original Paper format, whether its contribution is clear enough for that audience, and whether the formal requirements are met.

## Overall Assessment

### Recommendation
- [x] **Minor Revision**

### Confidence Score
4 — editorial judgement of fit is core; quantum technicalities are outside my competence.

### Summary Assessment
The manuscript asks whether quantum algorithms could ever beat classical methods for archaeological computation. It combines a rapid review of nine heritage applications, three benchmarked case studies (seriation, copper–chloride chemistry, compositional and shape classification) and a ten-row usefulness matrix, and concludes that none of the pairings is useful on current evidence. For AAS the paper is timely and unusually careful: the case data are archaeological, the classical baselines are strong, and the null results are reported with uncertainty and with the choices that favour the quantum side. Its most useful contribution for our readers is not the negative verdict itself but the three-level distinction (computational validity, archaeological validity, interpretive significance), the decision flowchart and the Box 1 checklist, which editors and referees can apply to future submissions. The main weaknesses for this venue are framing. The scope speaks to "archaeology" while AAS readers also work on bioarchaeology, ancient DNA, isotopes and other anthropological sciences, which the paper does not consider. The title promises an evaluation of archaeological validity that only one case carries out. Some framing was written for a theory-and-method journal. These are repairable without new analyses, so I recommend minor revision.

## Strengths

### S1: Archaeological data and strong classical baselines
Each case uses published archaeological datasets and compares the quantum arm with the standard classical methods archaeologists actually use (CA, LDA, RBF-SVM, CCSD(T)), not with weak strawmen.
**Evidence Anchor**: `text: §3.2 "We used nine published datasets of 5--77 assemblages, graves or levels"`

### S2: Transferable guidance for editors and referees
The flowchart and checklist turn the audit into something AAS referees can use on future quantum submissions; the checklist items come from controls the appraised studies missed.
**Evidence Anchor**: `figure: Fig. 3 and Box 1 (ten-item checklist)`

### S3: Honest reporting of nulls and of where choices favour the quantum side
The paper states where its accounting favours the quantum arm and reports intervals rather than only point estimates; this models good reporting practice for the journal.
**Evidence Anchor**: `text: §3.2 "Several choices favour the quantum side: the optimal threshold is assumed known"`

## Weaknesses

### W1: Scope ignores the anthropological-sciences half of the AAS readership
**Problem**: The tasks examined and the out-of-scope list are archaeological and archaeometric only. Population-genetic and phylogenetic inference from ancient DNA, Bayesian isotope mixing models and large radiocarbon models are core AAS topics with larger data and harder inference, and are not rated or set aside with a reason.
**Evidence Anchor**: `absence: §5.4 Limitations and §2.1 — expected a statement on bioarchaeological/aDNA/isotope computation; checked §1, §2.1, §5.1, §5.4, Fig. 2`
**Why it matters**: AAS readers in these areas will ask whether the verdict applies to them; a paper that says "archaeology" in its title but omits them looks narrower than it is, or overreaching.
**Suggestion**: Add one paragraph (Discussion or Limitations) stating which of these problem classes the verdict does or does not extend to and why, e.g. whether aDNA kinship/phylogenetic inference or Bayesian chronologies with thousands of dates change C1. Consider adding one row to Fig. 2 rated from the literature.
**Severity**: Major
**Confidence**: 4 — core expertise: AAS scope

### W2: Title promises more than the cases deliver on archaeological validity
**Problem**: The title and §1 say all three levels are tested, but archaeological validity is examined against independent evidence only in Case 1; Case 2 has no archaeological evidence at all, and Case 3 scores against assigned source labels.
**Evidence Anchor**: `text: §1 "We test all three with a rapid review and three case studies"`
**Why it matters**: AAS referees from archaeometry will read the title as a claim about validated inference and find it only partly kept.
**Suggestion**: Either shorten the title (e.g. "How useful are quantum algorithms for archaeology? Benchmarks and a usefulness audit") or state in §1 which case addresses which level.
**Severity**: Minor
**Confidence**: 4 — core expertise: editorial framing

### W3: Leftover JAMT framing and a template comment naming JAMT
**Problem**: `main.tex` line 1 still says the template is for JAMT, and §5.4 "Lessons for computational archaeology" is written for a theory-and-method audience. AAS readers will expect the practical, archaeometric implications first.
**Evidence Anchor**: `text: main.tex line 1 "author-year style for the Journal of Archaeological Method and Theory"`
**Why it matters**: A visible trace of a previous submission target can bias an editor; the framing affects reception.
**Suggestion**: Remove the comment; move the archaeometric guidance (Case 3 "Accuracy is not provenance", Case 2 "What this means for archaeometry") forward in the Discussion and shorten §5.4.
**Severity**: Minor
**Confidence**: 5 — core expertise

## Detailed Comments

### Title & Abstract
The abstract is 248 words, inside the 150–250 limit with almost no room. It is dense with numbers; AAS readers would benefit from one clear sentence of take-home guidance in place of one of the technical clauses (e.g. the selected-CI clause). Keywords are six and appropriate; consider adding "archaeological science".

### Introduction
Clear motivation and research question. The list of applications in the first paragraph sets up the review well.

### Methodology / Research Design
Adequate for a general reader. The single-reviewer, AI-assisted screening is disclosed, which AAS will accept for a rapid review if labelled as such.

### Results / Findings
Tables 2–4 are useful; Table 4 may be too technical for the main text of AAS and could move to the ESM with Fig. 1a retained.

### Discussion
See W1 and W3.

### Conclusion
The final sentence reads as a general methodological claim; keep it, but tie it to archaeological science.

### References
78 references; recent heritage-quantum literature well covered.

## Questions for Authors
1. Does the verdict extend to ancient-DNA and isotope inference problems, where datasets are larger?
2. Which single piece of guidance would you want an AAS reader without quantum training to take away?

## Minor Issues

### Layout
- Fig. 1 is placed as a float page `[p]`; check the final AAS layout.
- Box 1 is built with `\fbox`; Springer production may prefer it as a table or boxed text environment.

### Formal
- Online Resource naming (ESM_1 … ESM_6) is consistent with Springer practice.
- Declarations are complete: funding, competing interests, ethics, data and code availability, author contributions, AI use.

## Criterion-Bound Judgements

Calibration status: `NOT_CALIBRATED`. Criteria binding: `criteria_binding_unavailable` (no Target Criteria Brief supplied).

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | quality_rubrics | MEETS | §1 para 2 | First benchmark written for archaeologists | Fast-moving field | No |
| Methodological Rigor | quality_rubrics | NOT_ASSESSED | — | Reviewer 1's remit | — | — |
| Evidence Sufficiency | quality_rubrics | NOT_ASSESSED | — | Reviewer 1/2's remit | — | — |
| Argument Coherence | quality_rubrics | PARTLY_MEETS | W2 | Title vs. cases | — | Yes (repairable) |
| Writing Quality | quality_rubrics | MEETS | whole text | Plain and precise | — | No |
| Literature Integration | quality_rubrics | MEETS | §1, Table 2 | — | — | No |
| Significance & Impact | quality_rubrics | PARTLY_MEETS | W1 | Scope narrower than AAS readership | — | Yes (repairable) |

Unresolved decision-bearing criteria: argument coherence (W2) and significance for the full AAS readership (W1); both repairable by rewriting.
