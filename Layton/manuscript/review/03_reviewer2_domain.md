# Peer Review Report — Peer Reviewer 2 (Domain)

## Manuscript Information
- **Title**: How useful are quantum algorithms for archaeology? A usefulness audit with three case studies
- **Review Date**: 2026-12-02
- **Review Round**: Round 1

## Reviewer Information
- **Role**: Peer Reviewer 2 (Domain)
- **Identity**: Archaeologist specialising in seriation and relative chronology (correspondence analysis, Brainerd–Robinson similarity, Bayesian chronological modelling) and in compositional and provenance studies of ceramics and glass.
- **Review Focus**: Archaeological soundness of the seriation objectives, reference orders and accuracy measure; realism of the classification tasks; consistency of C5 ratings; who the guidance serves; missing literature.

## Overall Assessment
- **Recommendation**: Major Revision
- **Confidence**: 4 — core expertise in seriation and archaeometric classification; quantum methods outside my expertise.

### Summary Assessment
The paper tests quantum seriation and quantum-kernel classification on published archaeological datasets and argues that a better optimum or kernel does not give a better archaeological answer. This C5 argument is the most important one for archaeologists, and the Zuni results (CA 0.95 vs exact optima 0.84–0.85) are a striking demonstration that objective choice matters more than solver quality. The datasets are well-known and appropriate. However, the archaeological evidence is reported selectively: six datasets have reference orders but results are given for two, and the subset experiment uses only Zuni. How each reference order was built is not stated, which matters because a reference derived from ceramic type dates may itself favour CA. Several named methods (spectral seriation, optimal leaf ordering, Hubert's criterion) are uncited, and key seriation literature is absent. The guidance is written for researchers judging claims; conservators, heritage agencies and funders who are pitched quantum projects are mentioned only in passing. These are repairable with existing data, so I recommend major revision.

## Strengths

### S1: The C5 argument is demonstrated, not asserted
The Zuni comparison shows that a certified optimum of a standard objective recovers the chronology worse than CA, which supports the paper's central archaeological claim.
**Evidence Anchor**: `text: §4.2 "On the Zuni data (n = 57), CA recovered the reference order with $|\tau_b|${} = 0.95. The inertia and linear optima scored 0.85 and 0.84"`

### S2: Honest reporting of a counter-case
The paper reports that the path optimum beats CA on Nelson's stratified levels and draws the right conclusion that no objective is best everywhere.
**Evidence Anchor**: `text: §4.2 "On Nelson's stratified levels (n = 10), the path optimum (0.91) did better than CA (0.73)."`

### S3: Appropriate, well-known classification datasets with leakage-free preprocessing
The archdata pottery, glass and TRB tasks are standard teaching and benchmark sets, and log-ratio-style preprocessing is fitted on training folds only.
**Evidence Anchor**: `text: §3.4 "Compositions were log-transformed. All data were standardised and reduced by principal components to 4 or 8 dimensions. Every step was fitted on training folds only."`

## Weaknesses

### W1: Seriation accuracy reported for two of six referenced datasets
**Problem**: Six datasets have an independent reference order, but accuracy results are given only for Zuni and Nelson; the subset experiment draws only on Zuni.
**Evidence Anchor**: `text: §3.2 "Six datasets have an independent reference order: stratigraphic, dated or typological."`
**Why it matters**: The claim that "a better optimum did not mean a better chronology" is a general claim; with two datasets reported, readers cannot tell whether the other four agree, and the Nelson counter-case shows they may not.
**Suggestion**: Add a table with |τ_b| for CA, spectral, optimal leaf ordering and the three exact optima on all six referenced datasets, and either repeat the subset experiment on a second dataset (e.g. Münsingen) or state why Zuni alone is used.
**Severity**: Major
**Confidence**: 5 — core expertise

### W2: Construction of each reference order is not described
**Problem**: The paper does not say how the Zuni, Münsingen and other reference orders were built (stratigraphy, tree-ring dates, mean ceramic dates, typology).
**Evidence Anchor**: `absence: §3.2 Datasets — expected a per-dataset description of how the reference order was derived; checked §3.2, §4.2, Fig. 1 caption, Declarations`
**Why it matters**: If a reference order is derived from ceramic type date ranges, it is partly a frequency-based ordering and may favour CA, which would weaken the C5 conclusion.
**Suggestion**: For each referenced dataset, state the source and type of reference order, and discuss whether any is partly derived from the assemblage frequencies being seriated.
**Severity**: Major
**Confidence**: 5 — core expertise

### W3: Named methods are uncited and core seriation literature is missing
**Problem**: Spectral seriation, optimal leaf ordering and Hubert's linear criterion are used without citations, and the paper does not cite general seriation reviews and software (e.g. the R `seriation` package and its review literature) or deterministic frequency seriation work.
**Evidence Anchor**: `absence: §3.2 Classical methods — expected citations for spectral seriation, optimal leaf ordering and Hubert's linear criterion; checked §3.2, references list`
**Why it matters**: Archaeological readers need to see that the classical baselines are the standard ones and correctly implemented.
**Suggestion**: Cite the original sources for spectral seriation, optimal leaf ordering and Hubert's criterion, a seriation software reference, and recent archaeological seriation method papers (including iterative deterministic seriation); add a sentence on why these baselines were chosen.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W4: C5 ratings across rows are not explained consistently
**Problem**: Seriation rows are rated U on C5, while Bayesian chronology and routing are rated N, and both chemistry rows are rated N. The text explains seriation and chemistry but not why Bayesian chronology earns N when §5.2 argues its precision is rarely sample-limited.
**Evidence Anchor**: `figure: Fig. 2 — row "Bayesian chronology (MCMC)", C5 = N`
**Why it matters**: C5 is presented as the criterion most specific to archaeology; inconsistent use weakens it as a tool for others.
**Suggestion**: Add one sentence per row (or a supplementary table summarised in the main text) giving the C5 reason, and align the Bayesian chronology rating with the argument in §5.2.
**Severity**: Minor
**Confidence**: 4 — core expertise in chronology

### W5: Who the guidance serves is narrow
**Problem**: The flowchart and checklist address researchers and reviewers of new studies. Conservators, heritage agencies, funders evaluating proposals and researchers in institutions being offered quantum partnerships are not addressed, although they are the likeliest audience for inflated claims.
**Evidence Anchor**: `text: §5.3 "For readers and reviewers of new studies, we propose a ten-item checklist (Box 1)."`
**Why it matters**: The practical impact of the paper depends on reaching decision-makers, not only peer reviewers.
**Suggestion**: Add two or three sentences on how funders and heritage managers can use the flowchart (e.g. the questions to ask of a proposal), and note any differences in access to computing resources across research settings.
**Severity**: Minor
**Confidence**: 3 — adjacent to core expertise

## Detailed Comments
- **Case 3 tasks**: The pottery task (n = 48, three regions) is close to separable; it cannot discriminate between good models. Say this explicitly, so the TRB task carries the weight.
- **Glass task**: The Jackson (1992) glass data are cited "via Baxter (1994)"; check the original sample count and class definitions.
- **§5.3**: The C1 point about small archaeological datasets is right; it would help to give typical sizes from the literature (e.g. typical numbers of assemblages in published seriations).

## Questions for Authors
1. How was the Zuni reference order built, and does it use ceramic type dates?
2. Do the four referenced datasets not shown follow the Zuni pattern or the Nelson pattern?
3. Why is Bayesian chronology rated N on C5 when §5.2 argues precision is rarely limited by sample count?

## Minor Issues
- §3.2: "Münsingen-Rain" dataset: state which version (Hodson 1968 vs Kendall 1971 recoding) is used.
- §4.1: "visitor logistics" — routing for tourism is heritage management, not archaeology; say so where the matrix rates it.

## Criterion-Bound Judgements
Calibration status: `NOT_CALIBRATED`

| Dimension | Judgement | Evidence anchor(s) | Rationale | Decision bearing? |
|---|---|---|---|---|
| Evidence Sufficiency | PARTLY_MEETS | §4.2 | Two of six referenced datasets reported | Yes (W1, W2) |
| Literature Integration | PARTLY_MEETS | §3.2, references | Baselines uncited; seriation literature thin | No |
| Argument Coherence | PARTLY_MEETS | Fig. 2 | C5 ratings not explained per row | No |
| Significance & Impact | MEETS | §4.2, §5.3 | C5 argument is valuable to archaeologists | No |
| Methodological Rigor | NOT_ASSESSED | — | Statistical design left to Reviewer 1 | — |
| Originality | MEETS | §1 | New question for the field | No |
| Writing Quality | MEETS | — | Clear | No |
