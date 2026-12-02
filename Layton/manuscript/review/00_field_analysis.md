# Field Analysis Report (Phase 0)

## Paper Basic Information
- **Title**: How useful are quantum algorithms for archaeology? A usefulness audit with three case studies
- **Abstract length**: 234 words
- **Full text length**: about 6,500 words (main text, tables and captions)
- **Number of references**: 62
- **Source reviewed**: `Layton/manuscript/overleaf/main.tex` (current version, with Figures 1–3 as PDFs in `overleaf/figures/`)

## Field Analysis

| Dimension | Analysis Result |
|-----------|----------------|
| Primary Discipline | Archaeological method and theory / computational archaeology |
| Secondary Disciplines | Quantum computing (algorithms and resource estimation), computational chemistry for conservation science, machine-learning evaluation methodology |
| Research Paradigm | Mixed: rapid literature review + quantitative computational case studies + conceptual evaluation framework |
| Methodology Type | Rapid review (single reviewer); benchmark/simulation studies with statistical testing; analytical resource estimation; criteria-based rating framework (usefulness matrix) |
| Target Journal Tier | `criteria_binding_unavailable`. Field-general observation: a methodological assessment aimed at peer-reviewed archaeological-science and archaeological-method readerships |
| Paper Maturity | Pre-submission: full IMRaD structure, declarations, formatted bibliography, figures and a reporting checklist are in place; placeholders remain (email) |

## Target Journal
`criteria_binding_unavailable`

Note for the user: the project's configuration record (`paper_configuration_record.md`) names a target journal, but no confirmed target was supplied with this review request, so the Journal-Fit Reviewer is configured field-general. If you confirm the target in your reply, Card #1 will be configured for it.

## Coverage

| Part | Status |
|------|--------|
| Body sections (Introduction to Conclusion, Declarations) | read |
| Abstract and keywords | read |
| Table 1 (usefulness criteria) | read |
| Table 2 (published applications) | read |
| Figure 1 (evidence from Cases 1–3) | read (rendered image inspected) |
| Figure 2 (usefulness matrix) | read (rendered image inspected) |
| Figure 3 (decision flowchart) | read (rendered image inspected) |
| Box 1 (reporting checklist) | read |
| Reference list (`references.bib`, 62 entries) | read for keys and cross-references only; individual entries not checked |
| Embedded images other than figures | none |
| Appendices | none |
| Online Resources 1–6 (protocol, notebooks, matrix reasons, CSV tables) | not read: they are cited as supplementary material and are not part of the manuscript file |

Online Resources 1–6 were not supplied with the manuscript. The rating reasons in the matrix (Online Resource 5) and the review protocol (Online Resource 1) bear on several checks below. If you want the panel to see them, say so and I will include the repository files (`Layton/lit_scan/`, `Layton/usefulness_matrix/matrix.csv`, the case `results/` CSVs) as the supplement.

## Reviewer Configuration Cards

### Reviewer Configuration Card #1

**Role**: EIC
**Display role**: Journal-Fit Reviewer
**Identity Description**: Senior archaeological-science scholar with long editorial experience handling methodological and evaluative papers on computational methods in archaeology (seriation, multivariate statistics, machine learning), field-general; no journal or venue is named.
**Review Focus**:
  1. Check whether the research question and the four contributions are stated so that an archaeologist without quantum training can follow them [§1 Introduction].
  2. Check whether the paper's framing as an "audit" and its null results are positioned against prior critical evaluations of computational methods in archaeology [§1, refs bickler2021, huggett2015, marwick2017].
  3. Check whether length and balance (review, three cases, matrix, flowchart, checklist) suit a single research article, and whether any part belongs in the supplement [§3–§5; Fig. 1; Box 1].
**Will particularly care about**: Whether the contribution is more than "quantum computing does not help yet", that is, whether the criteria, flowchart and checklist give the archaeological readership a reusable tool.
**Possible blind spots**: Technical correctness of the quantum resource estimates and statistical tests.

### Reviewer Configuration Card #2

**Role**: Peer Reviewer 1
**Display role**: Peer Reviewer 1 — Methodology
**Identity Description**: Computational scientist specialising in benchmarking design and fault-tolerant quantum resource estimation (Toffoli/T counts, surface-code overheads), with experience in nested cross-validation and paired testing for small-sample classifier comparisons.
**Review Focus**:
  1. Check the Grover cost model (iteration count, hand-counted oracle Toffolis, surface-code assumptions) and the stated choices that favour the quantum side, and whether the crossover claims follow from them [§3.2 Fault-tolerant quantum arm; §4.2; Fig. 1a].
  2. Check the QPE double-factorisation estimates against the classical comparison chosen (largest exact CI) and whether approximate classical methods are treated consistently [§3.3; §4.3; Fig. 1b].
  3. Check the Case 3 evaluation design: nested repeated CV, balanced accuracy, corrected resampled t-test, multiple comparisons across tasks and models, and the extended-bandwidth sensitivity run [§3.4; §4.4; Fig. 1c].
  4. Check the rapid-review procedure (single reviewer, AI-assisted screening, two databases, truncated ranked set) for reproducibility and its effect on the "eight studies" claim [§3.1; §4.1].
**Will particularly care about**: Whether the "robust no-advantage" claims survive plausible changes in the assumptions, and whether the tests reported can carry the conclusions drawn from n = 48–118 datasets.
**Possible blind spots**: Archaeological meaning of the accuracy and ordering metrics; whether the chosen datasets are representative of archaeological practice.

### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2 — Domain
**Identity Description**: Archaeologist specialising in seriation and relative chronology (correspondence analysis, Brainerd–Robinson similarity, Bayesian chronological modelling) and in compositional/provenance studies of ceramics and glass.
**Review Focus**:
  1. Check whether the seriation objectives (path, linear, inertia), the reference orders and the |τ_b| accuracy measure are appropriate archaeologically, and whether the claim "a better optimum did not mean a better chronology" is supported across the nine datasets [§3.2 Datasets/Objectives; §4.2].
  2. Check whether the Case 3 tasks (pottery region, glass furnace site, TRB vessel form) and their preprocessing reflect current practice in compositional and morphometric analysis [§3.4; §4.4].
  3. Check whether C5 (archaeological payoff) is applied consistently across the ten pairings, including the Bayesian chronology and routing rows rated from literature only [§2.2; §5.1; Fig. 2; §5.3].
  4. Stakeholder scope: check whom the paper assumes the guidance serves (archaeologists, conservators, reviewers of new studies) and which practitioner groups or settings the flowchart and checklist address or omit [§5.3; Fig. 3; Box 1; §6].
  5. Check for missing seriation, archaeometry and digital-archaeology literature relevant to the claims [§1; §2.1; references].
**Will particularly care about**: That the archaeological side of each case is treated as rigorously as the computational side, so that C1 and C5 ratings are credible to archaeologists.
**Possible blind spots**: Quantum algorithm details and electronic-structure methods.

### Reviewer Configuration Card #4

**Role**: Peer Reviewer 3
**Display role**: Peer Reviewer 3 — Cross-disciplinary (conservation chemistry)
**Identity Description**: Conservation scientist and computational chemist working on copper-alloy corrosion (nantokite, copper hydroxychlorides, benzotriazole inhibition), with experience using CCSD(T), CASSCF and DMRG for transition-metal chlorides.
**Review Focus**:
  1. Check whether CuCl and [CuCl₄]²⁻ molecular models are adequate stand-ins for the bronze-disease questions named, given that the real systems are surfaces and solids in water [§3.3 Models; §4.3; §5.3].
  2. Check the active-space choices and the treatment of approximate classical competitors (DMRG, selected CI) behind the "conditionally useful, long-term" verdict [§4.3; §5.1; §5.2].
  3. Check whether the two conservation questions named (relative stability at museum humidity; inhibitor binding) would in practice be decided by better energies, and how the paper connects this to conservation decisions [§5.3].
**Will particularly care about**: Whether the only positive verdict in the paper rests on chemistry that conservation scientists would recognise as the right problem.
**Possible blind spots**: Seriation and classification cases; rapid-review methodology.

## Stakeholder Coverage

Seat: Card #3 (Peer Reviewer 2 — Domain), Review Focus item 4
Check: Whom the paper assumes its flowchart, checklist and verdicts serve (archaeologists, conservators, reviewers of new studies), and which practitioner groups or research settings they address or omit [§5.3; Fig. 3; Box 1; §6].
Competence basis: Archaeologist working on chronology and provenance practice, familiar with who uses these methods and in which settings.

## Review Strategy Recommendations
- This paper is highly cross-disciplinary. Coverage strategy: archaeological method (Card #3: §3.2, §3.4, §4.2, §4.4, §5.1, §5.3); quantum algorithms and evaluation design (Card #2: §3.1–§3.4, §4); conservation chemistry (Card #4: §3.3, §4.3, §5.3); positioning and contribution (Card #1: §1, §2.2, §5).
- Expected tension: Card #2 may judge the resource estimates as deliberately generous to the quantum side, while Card #4 may question whether the one positive verdict (fault-tolerant chemistry) is itself generous. The synthesizer should compare the two.
- The usefulness matrix ratings (Fig. 2) are the authors' own; several reviewers will need the rating reasons in Online Resource 5, which was not supplied.
- No text in the manuscript was found that addresses the reviewers or the panel.
