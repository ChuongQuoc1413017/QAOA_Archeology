# Peer Review Report

## Manuscript Information
- **Title**: How useful are quantum algorithms for archaeology? An empirical evaluation of computational advantage and archaeological validity in three case studies
- **Review Date**: 2026-12-03
- **Review Round**: Round 1 (AAS target)

## Reviewer Information

### Reviewer Role
Peer Reviewer 2 (Domain — computational archaeology)

### Reviewer Identity
Computational archaeologist specialising in seriation and chronology building and in multivariate classification of compositional data from ceramics and glass.

### Review Focus
Whether the seriation and classification tasks are set up and interpreted as an archaeologist would, whether the archaeological-validity findings are supported, and whether the literature is adequate. I consulted `references.bib` and `case1_resource_estimate/results/reference_groups.csv`.

## Overall Assessment

### Recommendation
- [x] **Major Revision**

### Confidence Score
4 — seriation and archaeometric classification are core; quantum parts are outside my expertise.

### Summary Assessment
The paper tests whether quantum algorithms help with seriation, compositional classification and corrosion chemistry, and concludes they do not on current evidence. From the archaeological side, the seriation case is the most interesting. It shows that exact optima of standard objectives can give a worse chronology than CA, and that apparent accuracy depends on how the reference order was built. That is a useful point for AAS readers independent of quantum computing. However, the archaeological-validity claim made in the abstract rests on very little. Among the independent references, only Nelson's ten levels distinguish the methods; Compiègne and Boves tie. Merzbach has a reference but is silently left out of both groups (the repository calls it "uncertain"). The compositional data are log-transformed and reduced by PCA without reference to log-ratio methods, which is the standard archaeometric treatment. The literature on seriation theory beyond the combinatorial strand, and on compositional data analysis, is thin. The quantum verdict does not depend on these issues, but the paper's archaeological claims do, and they need to be restated or supported. Hence major revision.

## Strengths

### S1: Separating dependent from independent reference orders
Distinguishing references built from the same counts (Zuni, Bornholm) from independent ones (strata, dated periods) is exactly the control most seriation comparisons lack.
**Evidence Anchor**: `text: §3.2 "The Bornholm and Zuni references are not independent of the data"`

### S2: "Accuracy is not provenance" is well argued
The paragraph explains why higher classification accuracy would not by itself improve a provenance argument (closed classes, overlapping groups, need for probabilities).
**Evidence Anchor**: `text: §4.4 "the classes are fixed in advance, so no classifier can report a find from an unsampled source"`

## Weaknesses

### W1: The independent-reference finding rests on one dataset
**Problem**: The abstract says optima "beat correspondence analysis where references were independent of the counts". In Table 3, Compiègne (n = 5) and Boves (n = 8) tie across all methods; only Nelson (n = 10) separates them. The text's "enough to merge or split ceramic phases" is asserted, not shown.
**Evidence Anchor**: `table: Table 3 — Compiègne and Boves equal across CA and optima; Nelson CA 0.73 vs path 0.91`
**Why it matters**: This is the paper's only direct test of archaeological validity, and it is presented as a general pattern.
**Suggestion**: Rephrase as "matched CA on two datasets and beat it on one (Nelson)"; either show the phase consequence on Nelson concretely (which levels move) or drop the merge/split sentence; add more stratified or independently dated datasets if any are available in archdata/folio.
**Severity**: Major
**Confidence**: 5 — core expertise

### W2: Merzbach's reference status is not stated
**Problem**: Merzbach has a reference order (house-generation phases) and appears in Table 3, but the text classes it neither as independent nor as dependent; the repository groups it as "uncertain". House-generation phases at Merzbach were themselves built partly from pottery decoration, so the omission is substantive.
**Evidence Anchor**: `absence: §3.2 and §4.2 — expected a statement of Merzbach's reference independence; checked §3.2, Table 3 caption, §4.2, Limitations`
**Why it matters**: Group means (0.91–0.92 vs 0.86) change if Merzbach is included; readers cannot reproduce the grouping from the text.
**Suggestion**: State that Merzbach is excluded from both groups and why; mark it in Table 3.
**Severity**: Minor
**Confidence**: 4 — the classification of Merzbach phases is debatable

### W3: Compositional data handled without log-ratio methods
**Problem**: Oxide and element concentrations are "log-transformed, standardised" then reduced by PCA. Archaeometric practice since Aitchison treats such data with log-ratio transforms (clr/ilr) to remove closure effects; neither Aitchison nor the archaeometric compositional-data literature is cited.
**Evidence Anchor**: `text: §3.4 "Compositions were log-transformed, standardised and reduced to 4 or 8 principal components"`
**Why it matters**: AAS archaeometrists will flag this first; it affects the classical and quantum arms equally, so the comparison stands, but the classical scores may be understated.
**Suggestion**: Use clr (or justify log without closure), cite Aitchison (1986) and Baxter & Freestone (2006) or similar, and note whether the result changes.
**Severity**: Minor
**Confidence**: 5 — core expertise

### W4: Seriation literature is narrow on probabilistic and Bayesian approaches
**Problem**: The seriation background covers combinatorial and CA approaches but not probabilistic/Bayesian seriation or its integration with radiocarbon chronologies, which is where computational cost actually grows in archaeological practice.
**Evidence Anchor**: `absence: §1 para 2, §2.1 and §5.3 — expected probabilistic/Bayesian seriation literature (e.g. Halekoh & Vach 2004; Buck & Sahu 2000); checked references.bib and §§1–5`
**Why it matters**: The C1 argument that "archaeological datasets are small" is weaker for Bayesian chronologies; the Bayesian chronology row in Fig. 2 is rated from literature alone.
**Suggestion**: Cite this strand and say whether it changes the C1 rating for Bayesian chronology.
**Severity**: Minor
**Confidence**: 4

## Detailed Comments

### Introduction
Good positioning relative to earlier critical testing of computational methods (Bickler; Marwick; Glowacki et al.).

### Methodology
- Three datasets without reference orders (Münsingen, Mississippi Valley, Tell el-Far'ah) contribute only to timing; say so.
- |τb| is reasonable; note that it ignores direction, which is standard for seriation.

### Results
- Table 3: CA on Bornholm (0.81) vs optima (0.80) is a tie, not a CA win; the text's "CA did better (0.88 against 0.82)" is a mean dominated by Zuni.

### Discussion
- "the main limits on a chronology are the data and the model" — agreed; this is the strongest archaeological sentence in the paper and could open §5.3.

### References
- Missing: Aitchison (1986) compositional data; probabilistic seriation. Otherwise current and appropriate.

## Questions for Authors
1. Which Nelson levels change position between CA and the path optimum, and would that change a ceramic phase assignment?
2. Is Merzbach excluded from the group means, and on what grounds?
3. Do Case 3 scores change with a clr transform?

## Minor Issues
- §3.2: "Pueblo San Cristobal" — add the accent if the source uses it (Cristóbal).
- Table 3 caption: explain the asterisk next to the dataset names in the body text too.

## Criterion-Bound Judgements

Calibration status: `NOT_CALIBRATED`. Criteria binding: `criteria_binding_unavailable`.

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | quality_rubrics | MEETS | S1 | Reference-dependence point is useful | — | No |
| Methodological Rigor | quality_rubrics | PARTLY_MEETS | W3 | Compositional treatment | — | No |
| Evidence Sufficiency | quality_rubrics | PARTLY_MEETS | W1, W2 | Archaeological-validity claim on one dataset | — | Yes |
| Argument Coherence | quality_rubrics | MEETS | §4.4 | — | — | No |
| Writing Quality | quality_rubrics | MEETS | — | — | — | No |
| Literature Integration | quality_rubrics | PARTLY_MEETS | W3, W4 | Gaps in two strands | — | No |
| Significance & Impact | quality_rubrics | MEETS | §5.4 | — | — | No |

Unresolved decision-bearing criterion: evidence sufficiency for the archaeological-validity claim (W1). Repairable by restating the claim or adding datasets.
