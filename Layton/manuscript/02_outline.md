# Phase 2 · Paper outline (for author approval)

*2026-12-02 · Target: Journal of Archaeological Method and Theory (Springer) · Configuration:
[paper_configuration_record.md](paper_configuration_record.md)*

## Working title

**How useful are quantum algorithms for archaeology? A usefulness audit with three case studies**

Alternative: *Quantum computing and archaeology: where it could help, where it cannot, and how to tell.*

## Structure pattern

IMRaD with a review component. Main thesis, stated in the Introduction and argued throughout:

> Whether quantum computing is useful to archaeology does not depend on how many qubits a machine has. It depends on
> two things: whether the problem has a better-than-quadratic quantum speed-up, and whether a better answer would
> change the archaeological interpretation. In our three cases and the published studies, only fault-tolerant
> simulation of corrosion chemistry passes the first test, and none passes the second directly.

## Length budget (to stay under 20 pages)

| Part | Words |
|---|---|
| Abstract (150–250) | 230 |
| 1 Introduction | 750 |
| 2 Background: quantum algorithms and a definition of "useful" | 900 |
| 3 Materials and methods | 1,300 |
| 4 Results | 2,000 |
| 5 Discussion | 1,250 |
| 6 Conclusion | 300 |
| **Main text** | **6,500** |
| Declarations, captions | about 400 |
| References (about 60) | not counted |

Floats: **2 tables and 3 figures** in the main text. Everything else goes to the Electronic Supplementary Material
(ESM): the four detailed notebooks, the CSVs and the full matrix with reasons. The page count is checked after the
first LaTeX build. If it is over 19 pages, §2 and §3 are cut first.

## Detailed outline

### Abstract (~230 words)
Structured as background, aim, methods, results and conclusion, with no citations. It has to state the result plainly:
- 1 of 10 pairings is conditionally useful, in the long term;
- no near-term pairing is useful;
- the payoff to archaeology is never directly favourable.

Keywords (4–6): quantum computing; seriation; archaeometry; machine learning; corrosion; research evaluation.

### 1 Introduction (~750)
**Purpose:** create the need for an audit and state the RQ. **Serves:** RQ framing.
- 1.1 Quantum computing is entering heritage papers fast: 7 of 8 applied studies are from 2025–26 (D1–D8). Hype and
  real progress look alike from outside the field (Hoefler et al. 2023).
- 1.2 Archaeologists have no way to judge these claims. There is no review, benchmark or criterion for this
  discipline. The only heritage review-style paper is about cryptography (Trček 2025).
- 1.3 RQ and four sub-questions: mapping, evidence, payoff, guidance.
- 1.4 Contributions:
  1. the first rapid review of the field;
  2. three case studies with strong classical baselines, one per algorithm family;
  3. a five-criterion usefulness matrix with an explicit verdict rule;
  4. a decision flowchart and a reporting checklist.
- 1.5 Position: an audit, not advocacy. Null results are findings.

**Transition:** to judge usefulness we first need to say what quantum algorithms can and cannot do, in terms an
archaeologist can use.

### 2 Background (~900)
**Purpose:** give an archaeologist just enough quantum computing to follow the argument, and define usefulness.
**Serves:** sub-question 1 (mapping).
- 2.1 Four algorithm families mapped to archaeological tasks (~450):
  - optimisation (QAOA, annealing, Grover) → seriation, sequencing, routing;
  - sampling and amplitude estimation → Bayesian chronology;
  - quantum ML (kernels, variational classifiers) → provenance and typology;
  - quantum simulation (VQE, QPE) → archaeometric materials chemistry.

  For each family: the kind of speed-up (heuristic, quadratic or super-quadratic) and the hardware era (NISQ or
  fault-tolerant). Sources: Preskill 2018; Grover 1996; Farhi et al. 2014; Montanaro 2015; Havlíček et al. 2019;
  Peruzzo et al. 2014; McArdle et al. 2020; Babbush et al. 2021.
- 2.2 What "useful" means: criteria C1–C5 (~450).
  - **Table 1:** the criteria, the question each asks and the F/N/U rating rules.
  - The verdict rule: C1 and C2 must both be favourable, then C3 sets the horizon. The rule is applied
    mechanically, which makes the verdicts reproducible.
  - Why C5 (archaeological payoff) is included. Computer-science audits leave it out, but a solver that optimises
    the wrong objective faster is of no use to archaeology.

**Transition:** we apply these criteria to evidence from two sources, the literature and our own cases.

### 3 Materials and methods (~1,300)
**Serves:** sub-question 2 (evidence).
- 3.1 Rapid review (~250): sources (OpenAlex, arXiv, web check); five search strands; inclusion rules; one AI-assisted
  reviewer; full-text appraisal of D2–D4 and D6. Rapid-review simplifications are stated openly. The PRISMA-style
  counts go in the ESM.
- 3.2 Case 1, seriation (~400):
  - 9 published datasets (n = 5–77) with independent stratigraphic or typological orders;
  - Brainerd–Robinson dissimilarity; three objectives (path, linear, inertia);
  - classical baselines: correspondence analysis, spectral seriation, OLO, Held–Karp, subset DP, enumeration;
  - near-term arm: XY-QAOA in simulation and on the IBM Fez noise model;
  - fault-tolerant arm: a Grover/Dürr–Høyer cost model with hand-counted Toffolis, at 1–100 µs per Toffoli, against
    1 to 10⁶ classical cores;
  - accuracy measured by Kendall |τ_b| against the independent order.
- 3.3 Case 2, bronze-disease chemistry (~300):
  - CuCl and [CuCl₄]²⁻ as molecular models of the nantokite → hydroxychloride cycle (Scott 2000);
  - PySCF references: RHF, CCSD(T), CASCI/CASSCF;
  - VQE (UCCSD-type ansatz) in noiseless simulation with a shot-count estimate;
  - QPE resource estimate with double factorisation (Lee et al. 2021; von Burg et al. 2021) for active spaces
    beyond exact CI.
- 3.4 Case 3, classification (~350):
  - three archdata tasks: pottery → region (n = 48), glass → furnace site (n = 105), TRB vessel → form (n = 118);
  - fidelity quantum kernel with a ZZ feature map and a bandwidth parameter;
  - six classical models plus a majority-class baseline;
  - nested, repeated cross-validation (50 test folds); balanced accuracy; corrected resampled t-test (Nadeau &
    Bengio 2003);
  - a finite-shot arm (1,024 shots) and a hardware cost count.
- 3.5 Reproducibility (~ in 3.4): code and notebooks in the ESM and a public repository.

**Transition:** the results follow the same order, with the literature first.

### 4 Results (~2,000)
- 4.1 The published record (~450). **Table 2:** D1–D8 compact (task, method, platform, classical comparison).
  Findings:
  - all studies are simulator-only, with 2–10 qubits;
  - no study covers seriation or Bayesian chronology;
  - where the classical comparison is reported in enough detail, classical methods match or win (D2: decision tree
    72.6 % vs QSVC 52.1 %, against a 48.9 % majority class);
  - the two "quantum wins" claims (D4, D6) lack variance, tuned baselines or a check against the exact optimum.
- 4.2 Case 1 (~550):
  - classical exact solvers finish in milliseconds up to n ≈ 20;
  - the objective matters more than the solver (Zuni: inertia |τ| 0.85 vs path 0.22; CA 0.95; exact optima
    significantly worse than CA at n = 12 and 16);
  - QAOA: P(valid) = 0 at n = 4 on the Fez noise model; 12–30k shots at n = 10;
  - Grover never beats DP for path and linear; for inertia it wins only at n = 16–19, where both machines take days
    to decades. **Figure 1a.**
- 4.3 Case 2 (~500):
  - CAS(6,6) captures only 2–5 mHa of 410–461 mHa correlation energy (23 mHa at 4.5 Å);
  - VQE matches exact CASCI within 0.052 mHa but needs 5–36 M shots, where CASCI takes < 0.2 s;
  - QPE beyond exact CI: 1,417–5,090 logical qubits, 4.1 h–4.4 days at 10 µs per Toffoli. **Figure 1b.**
- 4.4 Case 3 (~500):
  - balanced accuracy table in prose (QK 0.95/0.88/0.72 vs best classical 0.96/0.90/0.87);
  - never significantly better; significantly worse on TRB with the pre-specified grid; catches up with an extended
    bandwidth, becoming classical-like;
  - 1–7 M circuit runs per fit vs < 1 ms. **Figure 1c.**

**Transition:** the matrix brings the four sources of evidence into one judgement per pairing.

### 5 Discussion (~1,250)
**Serves:** sub-questions 3 (payoff) and 4 (guidance).
- 5.1 The usefulness matrix (~400). **Figure 2:** 10 pairings × C1–C5 with verdicts. One conditionally useful
  pairing (R9) and one long-term only (R10), both fault-tolerant chemistry; eight not useful or unlikely to be.
- 5.2 Why the type of speed-up decides (~300):
  - quadratic gains are swamped by error-correction overheads at archaeological sizes (Babbush et al. 2021; our
    crossover);
  - heuristic methods give no guarantee;
  - data loading and dequantisation limits for QML (Aaronson 2015; Tang 2019; Huang et al. 2021; kernel
    concentration in Thanasilp et al. 2024).
- 5.3 Payoff to archaeology, and guidance (~300):
  - better optimisation of the wrong objective does not help;
  - **Figure 3:** the decision flowchart;
  - the 10-item reporting checklist (as a boxed list, or moved to the ESM if space is short).
- 5.4 What would change the verdict, and limitations (~250):
  - errors well below today's targets, or faster Toffolis, move only R3 and R9;
  - one-reviewer rapid review; D1 read at metadata level only; hand-counted gate costs; noiseless VQE; small
    datasets;
  - quantum sensing, a different technology, is outside the scope but may matter more for field archaeology.

### 6 Conclusion (~300)
The three-sentence answer to the RQ, what archaeologists should do now (use classical methods; demand the checklist),
and the one long-term research direction worth watching (fault-tolerant simulation of corrosion and pigment
chemistry).

### Declarations (Springer required)
- Funding: none.
- Competing interests: none.
- Data and code availability.
- Author contribution: sole author.
- AI-use disclosure: the review screening, code and drafting were assisted by an AI tool; the author checked them.

## Evidence map

| Section | Main sources | Project evidence |
|---|---|---|
| 1 | D1–D8, Trček 2025, Hoefler et al. 2023 | rapid_review.md §1 |
| 2.1 | Preskill 2018, Grover 1996, Farhi et al. 2014, Montanaro 2015, Havlíček et al. 2019, Peruzzo et al. 2014, McArdle et al. 2020, A2–A4 | scope_memo.md §4–5 |
| 2.2 | Babbush et al. 2021 | usefulness_matrix (criteria, verdict rule) |
| 3.1 | — | rapid_review.md §2, fulltext_appraisal.md |
| 3.2 | Petrie 1899, Brainerd 1951, Robinson 1951, Kendall 1971, Held & Karp 1962, Bellman 1962, George & Pothen 1997, Hadfield et al. 2019, Dürr & Høyer 1996, Boyer et al. 1998, Gidney 2018, dataset sources | qseriate E1–E14; case1_resource_estimate |
| 3.3 | Scott 2000/2002, Sun et al. (PySCF), Lee et al. 2021, von Burg et al. 2021 | case2_chemistry |
| 3.4 | Tubb et al. 1980, Baxter 1994, Carlson 2017, Havlíček et al. 2019, Shaydulin & Wild 2022, Nadeau & Bengio 2003 | case3_qml |
| 4.1 | D1–D8 | Table 2 |
| 4.2–4.4 | — | Figure 1 (three-panel evidence figure from notebook 4) |
| 5.1 | A1, Lee et al. 2023 | Figure 2 (matrix) |
| 5.2 | Babbush et al. 2021, Aaronson 2015, Tang 2019, Huang et al. 2021, Thanasilp et al. 2024, Slattery et al. 2023, Zalka 1999 | crossover.csv |
| 5.3 | Montanaro 2015, Bronk Ramsey 2009 | Figure 3 (flowchart), checklist |
| 5.4 | Trček 2025 | — |

Review criteria binding: `criteria_binding_unavailable`. No JAMT review form was supplied, so this outline makes no
claim to match the venue's review criteria beyond its published author guidelines.
