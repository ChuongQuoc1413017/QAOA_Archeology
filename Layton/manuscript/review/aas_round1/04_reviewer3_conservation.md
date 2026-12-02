# Peer Review Report

## Manuscript Information
- **Title**: How useful are quantum algorithms for archaeology? An empirical evaluation of computational advantage and archaeological validity in three case studies
- **Review Date**: 2026-12-03
- **Review Round**: Round 1 (AAS target)

## Reviewer Information

### Reviewer Role
Peer Reviewer 3 (Cross-disciplinary — conservation science / heritage practice)

### Reviewer Identity
Conservation scientist working on copper-alloy corrosion who also uses computational chemistry and advises heritage agencies on technology adoption.

### Review Focus
Whether the copper–chloride models and their link to bronze disease are sound, whether the practical guidance is usable by conservators, agencies and funders, and whom the guidance assumes will benefit or bear costs.

## Overall Assessment

### Recommendation
- [x] **Minor Revision**

### Confidence Score
4 — core in corrosion and conservation practice; resource estimation adjacent.

### Summary Assessment
Case 2 asks whether quantum simulation of CuCl and [CuCl4]2− could help understand bronze disease. The chemistry is handled carefully: the paper says plainly that a bond scan is not a step in bronze disease and that real systems are surfaces in water. The verdict that approximate classical methods already reach comparable active spaces is fair. The practical guidance is a genuine strength. A flowchart that a heritage agency can apply to a proposal is more than most methodological papers offer. My concerns are about the conservation framing and about stakeholders. The paper says computation "would not change what a conservator does". That is too strong as stated: conservation decisions already draw on thermodynamic modelling, for example of the relative humidity thresholds for nantokite reactivity, and better models of inhibitor binding could inform treatment choice. The guidance also assumes a reader who can obtain a resource estimate and a benchmark against the best approximate method, which smaller institutions and agencies cannot easily commission. These are framing issues and are repairable.

## Strengths

### S1: Honest limits on the molecular models
The paper states that the bond scan is only a generic test of multireference character and that real problems involve surfaces, water and kinetics.
**Evidence Anchor**: `text: §3.3 "A scan of the CuCl bond is not a step in bronze disease"`

### S2: Guidance addressed to agencies and conservators
The flowchart and checklist are explicitly offered to funders, heritage agencies and conservators; the first questions are answerable without quantum expertise.
**Evidence Anchor**: `text: §5.3 "The flowchart and checklist also serve funders and heritage agencies that receive proposals for quantum projects"`

## Weaknesses

### W1: "Would not change what a conservator does" overstates the case
**Problem**: The paper concludes that computation could complement experiment but would not change conservation practice. Thermodynamic and kinetic modelling already informs RH set-points for chloride-contaminated bronzes and the choice of inhibitors; more accurate surface chemistry could refine those.
**Evidence Anchor**: `text: §5.3 "Computation could complement experiment for steps that experiments cannot isolate, but it would not change what a conservator does"`
**Why it matters**: This sentence anchors the C5 rating (interpretive significance) for both chemistry pairings; conservation-science readers of AAS will contest it.
**Suggestion**: Rephrase to "would change practice only indirectly, through better-founded storage thresholds or inhibitor choice", and keep C5 at N with that justification.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W2: Guidance assumes the reader can commission a resource estimate and benchmark
**Problem**: Passing the flowchart leads to "commission a resource estimate and compare it with the best approximate classical method". Agencies and small museums receiving proposals rarely have that capacity; the paper does not say who should do this or what a non-specialist reviewer can check on their own.
**Evidence Anchor**: `figure: Fig. 3 — terminal box "commission a resource estimate and compare it with the best approximate classical method"`
**Why it matters**: The stated beneficiaries (funders, agencies, conservators) are the readers least able to follow the final step; the cost falls on them or on applicants.
**Suggestion**: Add one sentence on who carries out this step (applicant, independent quantum expert) and mark which Box 1 items a non-specialist can verify from the proposal text alone.
**Severity**: Minor
**Confidence**: 4 — based on advising agencies

### W3: Stakeholders outside well-resourced research settings are not considered
**Problem**: The verdicts and guidance address researchers and funders; they do not consider institutions or communities that bear costs of quantum hype (diverted funding, cloud compute costs) or who hold the collections studied.
**Evidence Anchor**: `absence: §5.3 and §6 — expected a note on who bears the costs of adopting or rejecting such methods; checked §1, §5.3, §5.5, §6`
**Why it matters**: For an applied audience, the cost side of the recommendation matters as much as the benefit side.
**Suggestion**: One or two sentences in §5.3 on opportunity cost for heritage budgets.
**Severity**: Minor
**Confidence**: 3

## Detailed Comments

### Methodology (Case 2)
- Spin states and basis sets are in Online Resource 3; give the [CuCl4]2− geometry type (D2d flattened tetrahedron?) in the main text, since it determines the active space.
- CCSD(T) recovering "410–461 mHa of valence correlation energy" — specify the frozen core and basis to make this interpretable.

### Discussion
- Nantokite stability at museum humidity: cite the experimental RH thresholds (e.g. Scott 2002 or Organ-type studies) to show what computation would refine.

## Questions for Authors
1. What specific conservation decision would a chemically accurate [CuCl4]2− energy inform?
2. Who, in your view, should perform the resource estimate that Fig. 3 asks for when an agency reviews a proposal?

## Minor Issues
- Fig. 1b caption: "the dip at 17 orbitals reflects a single hole" — explain for non-chemists.

## Criterion-Bound Judgements

Calibration status: `NOT_CALIBRATED`. Criteria binding: `criteria_binding_unavailable`.

| Dimension | Criterion source | Judgement | Evidence anchor(s) | Rationale | Uncertainty / scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | quality_rubrics | NOT_ASSESSED | — | — | — | — |
| Methodological Rigor | quality_rubrics | MEETS | S1 | Case 2 sound | — | No |
| Evidence Sufficiency | quality_rubrics | PARTLY_MEETS | W1 | Conservation claim stronger than evidence | — | No |
| Argument Coherence | quality_rubrics | MEETS | — | — | — | No |
| Writing Quality | quality_rubrics | MEETS | — | — | — | No |
| Literature Integration | quality_rubrics | NOT_ASSESSED | — | — | — | — |
| Significance & Impact | quality_rubrics | MEETS | S2 | Practical guidance | Stakeholder gaps (W2, W3) | No |

No decision-bearing criterion is unresolved from this seat; all findings are repairable by rewording.
