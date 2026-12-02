# Field Analysis Report — AAS re-target, round 1

Date: 2026-12-03. Mode: `full`. Manuscript: `overleaf/main.tex` (as of 2026-12-03 01:11).

## Paper Basic Information
- **Title**: How useful are quantum algorithms for archaeology? An empirical evaluation of computational advantage and archaeological validity in three case studies
- **Abstract length**: 248 words (AAS limit 150–250)
- **Full text length**: about 5,000 words of running text, excluding tables, captions, Box 1 and references
- **Number of references**: 78 entries in `references.bib`
- **Display items**: 4 tables, 3 figures, 1 box

## Field Analysis

| Dimension | Analysis Result |
|-----------|----------------|
| Primary Discipline | Computational archaeology / archaeometry (method evaluation) |
| Secondary Disciplines | Quantum computing (algorithms and resource estimation); computational chemistry of copper corrosion; machine learning for compositional classification |
| Research Paradigm | Quantitative, with a rapid literature review component |
| Methodology Type | Comparative benchmarking (computational experiments) + rapid review + criterion-based rating (usefulness matrix) |
| Target Journal Tier | *Archaeological and Anthropological Sciences* (Springer); article type: Original Paper; track: none given |
| Paper Maturity | Pre-submission: complete structure, two prior review rounds answered (`review/08`, `10`, `11`), APA references, but the template header and some framing still name JAMT (`main.tex` line 1) |

## Target Journal
*Archaeological and Anthropological Sciences* — Original Paper (author-confirmed in chat on 2026-12-03). No Target Criteria Brief or binding manifest was supplied, so seats record `criteria_binding_unavailable` for the formal criteria binding; venue fit is judged from the Journal-Fit Reviewer's field expertise.

## Coverage

| Part | Status |
|------|--------|
| Title, abstract, keywords | read |
| §1 Introduction, §2 Background, §3 Materials and methods, §4 Results, §5 Discussion, §6 Conclusion | read |
| Table 1 (criteria), Table 2 (studies), Table 3 (seriation accuracy), Table 4 (Grover resources) | read (LaTeX source) |
| Fig. 1 (three-case evidence), Fig. 2 (usefulness matrix), Fig. 3 (flowchart) | read (rendered from `figures/*.pdf`) |
| Box 1 (checklist) | read |
| Statements and declarations | read |
| References (`references.bib`) | not read in Phase 0 — supplied; Peer Reviewer 2 will consult it |
| Online Resource 1 (`supplement/ESM_1.pdf`) and Online Resources 2–6 (notebooks, CSV zip) | not read in Phase 0 — supplied; Peer Reviewer 1 will consult them where a claim depends on them |
| Embedded images inside text | none |
| Appendices in the main text | none |

No part is unreadable; nothing needs to be re-supplied.

## Reviewer Configuration Cards

### Reviewer Configuration Card #1

**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Associate Editor of *Archaeological and Anthropological Sciences* handling archaeometry and quantitative-methods submissions; background in archaeological science (materials analysis and provenance) with experience editing method-evaluation papers for a broad archaeological-science readership.
**Review Focus**:
  1. Check whether the framing, title and conclusions speak to AAS's archaeological-science readership rather than to a theory/method audience; note leftover JAMT-specific framing [title; §1; §5.4; `main.tex` line 1 comment].
  2. Check whether the contribution beyond "quantum computing does not help yet" is stated clearly enough to justify an Original Paper — e.g. the three-level evaluation and the flowchart/checklist [§1 para 3; §5.3; Fig. 3; Box 1].
  3. Check AAS formal requirements: abstract length and structure, keywords, statements and declarations, ESM naming, data/code availability [abstract; Statements and Declarations; Supplementary information].
**Will particularly care about**: Whether an archaeological scientist who never uses quantum computing would find the paper worth reading, and whether the paper is the right length and balance for AAS.
**Possible blind spots**: Technical correctness of the resource estimates and the chemistry.

### Reviewer Configuration Card #2

**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1 — Methodology
**Identity Description**: Researcher in quantum algorithms and benchmarking methodology, specialising in fault-tolerant resource estimation (surface-code overheads, Toffoli counting) and in fair empirical comparison of quantum heuristics (QAOA, quantum kernels) with classical baselines.
**Review Focus**:
  1. Check whether the Grover resource accounting and the classical run-time extrapolation support the crossover claims, and whether the excluded overheads are disclosed consistently [§3.2; Table 4; Fig. 1a; §4.2 "Fault-tolerant Grover search"].
  2. Check whether the QAOA/QUBO setup (depth p = 1, no error mitigation, penalty sweep) and the quantum-kernel tuning are fair tests rather than straw men, and whether the "choices favour the quantum side" statement holds [§3.2; §3.4; §4.2; §4.4].
  3. Check the statistical design of Case 3 and the Zuni subset tests (nested CV, corrected resampled t-test, Holm correction, 0.05 margin) and whether the reported intervals support the stated exclusions [§3.4; §4.4; Online Resources 4 and 6].
  4. Check whether the QPE cost estimates and the SCI benchmark are set up so that "neither shown nor ruled out" follows [§3.3; §4.3; Fig. 1b].
**Will particularly care about**: Whether each null result is a genuine null or an artefact of an under-powered or under-tuned quantum arm.
**Possible blind spots**: Archaeological meaning of seriation accuracy; conservation relevance.

### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2 — Domain (computational archaeology)
**Identity Description**: Computational archaeologist specialising in seriation and chronology building (correspondence analysis, combinatorial seriation, Bayesian chronologies) and in multivariate classification of compositional data from ceramics and glass.
**Review Focus**:
  1. Check whether the seriation datasets, reference orders and the |τb| accuracy measure are appropriate, and whether the "depends on the reference" conclusion is supported [§3.2; Table 3; §4.2 second paragraph].
  2. Check whether the compositional classification tasks and their treatment (log-transform, PCA, balanced accuracy) follow good archaeometric practice, and whether "accuracy is not provenance" is argued correctly [§3.4; §4.4 "Accuracy is not provenance"].
  3. Check literature coverage: seriation and archaeometric statistics literature, the rapid review's completeness, and whether AAS-relevant prior work is cited [§1; §2; §4.1; Table 2; `references.bib`].
  4. Check whether the usefulness-matrix ratings for the tasks rated from literature alone (routing, Bayesian chronology, image classification) are justified [§5.1; Fig. 2; Online Resource 5].
**Will particularly care about**: Whether the archaeological validity level is really tested, or whether the paper mostly tests computational validity.
**Possible blind spots**: Quantum resource estimation details; quantum chemistry.

### Reviewer Configuration Card #4

**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3 — Cross-disciplinary (conservation science / heritage practice)
**Identity Description**: Conservation scientist working on copper-alloy corrosion (bronze disease, chloride stabilisation, benzotriazole treatment) who also uses computational chemistry (DFT and wavefunction methods) and advises heritage agencies on technology adoption.
**Review Focus**:
  1. Check whether the CuCl and [CuCl4]2− models and the stated link to bronze disease are chemically and conservationally sound, and whether the limits of molecular models are stated adequately [§3.3; §4.3; §5.3 first paragraph; Limitations].
  2. Check whether the practical guidance (flowchart, checklist) would be usable by conservators, heritage agencies and funders as claimed [§5.3; Fig. 3; Box 1].
  3. Stakeholder scope: check whom the manuscript assumes will benefit from its verdicts and guidance, who bears the cost of following or ignoring them (e.g. researchers, funders, conservators, institutions without computing resources), and who is not considered [§1; §5.3 last paragraph; §6].
**Will particularly care about**: Whether "would not change what a conservator does" is a fair reading of conservation practice.
**Possible blind spots**: Seriation methodology; statistical testing in Case 3.

## Stakeholder Coverage

Seat: Card #4 (Peer Reviewer 3 — Cross-disciplinary), Review Focus item 3
Check: whom the manuscript assumes will benefit from its verdicts and guidance, who bears the cost of following or ignoring them, and who is not considered [§1; §5.3 last paragraph; §6]
Competence basis: advises heritage agencies on technology adoption and works in conservation practice, so can judge who acts on such guidance and at what cost

## Review Strategy Recommendations
- The paper is highly cross-disciplinary. Coverage: archaeology/archaeometry → Peer Reviewer 2 (§3.2, §3.4, §4.2, §4.4); quantum computing → Peer Reviewer 1 (§3.2–3.4 quantum arms, Table 4, Fig. 1); chemistry/conservation → Peer Reviewer 3 (§3.3, §4.3, §5.3).
- Two earlier simulated rounds (JAMT) already exist in `review/`. Reviewers judge the current text on its merits; they should not assume earlier points were fixed without checking.
- Expected tension: Peer Reviewer 1 may push for stronger quantum arms (deeper QAOA, error mitigation), while the Journal-Fit Reviewer may push for a shorter, more archaeology-centred paper.
- No manuscript text was found that addresses reviewers or tries to direct the review.
