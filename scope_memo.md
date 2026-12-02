# Scope memo: How useful are quantum algorithms for archaeology?

*Draft 1 · 2026-11-29 · status: for discussion*

## 1. Why this memo

The project so far (`../qseriate`, experiments E1–E14) asked one question: can QAOA solve archaeological
seriation? This memo widens the question to **whether, where and when quantum algorithms are useful to archaeology
at all**. The seriation benchmark is kept and becomes the first, most detailed case study.

## 2. Research question

> **RQ.** For which archaeological computational problems could quantum algorithms plausibly beat the best
> classical methods, under what resource assumptions, and would a better solution change the archaeological
> interpretation?

Sub-questions:

1. **Mapping.** Which archaeological tasks fit which quantum algorithm families (optimisation, sampling and
   amplitude estimation, quantum machine learning, quantum simulation)?
2. **Evidence.** For a representative task in each family, how does a quantum approach compare with a strong
   classical baseline, now (simulated and noisy hardware) and in a fault-tolerant future (resource estimates)?
3. **Payoff.** When a quantum method finds a better solution to the stated objective, does the archaeological
   result (the chronology, the classification, the material interpretation) actually improve?
4. **Guidance.** What simple decision rule can an archaeologist use to judge a proposed quantum application?

## 3. Position

This is a **usefulness audit, not advocacy**. Negative and null results count as findings. The paper succeeds if
an archaeologist can read it and tell a credible quantum application from hype.

## 4. Evaluation criteria ("usefulness")

Every task × algorithm pairing is scored on the same five criteria:

| # | Criterion | Question asked |
|---|---|---|
| C1 | Classical difficulty in practice | Is the problem actually hard at the sizes archaeologists work with? |
| C2 | Type of speedup | Exponential (simulation), quadratic (Grover, amplitude estimation), heuristic or unknown (QAOA, annealing, QML)? |
| C3 | Resources | Logical/physical qubits, two-qubit or T gates, shots, wall-clock time vs the classical runtime |
| C4 | Input/output cost | Cost of loading the data and of reading the answer out (shots to reach a target confidence) |
| C5 | Archaeological payoff | Does a better objective value give a better interpretation? |

Each criterion is rated favourable / neutral / unfavourable, with the evidence behind each rating.

## 5. Scope

### In scope

| Family | Archaeological task | Status |
|---|---|---|
| Combinatorial optimisation (QAOA, annealing, Grover) | Seriation; noted only: Harris-matrix ordering, fragment refitting, survey routing | **Case 1:** done, plus a resource estimate |
| Quantum simulation (VQE, phase estimation) | Archaeometric materials chemistry: corrosion, pigments, glass weathering, dating mechanisms | **Case 2:** new |
| Quantum machine learning (quantum kernels, variational classifiers) | Classifying artefacts from composition or measurement data | **Case 3:** new |
| Sampling and amplitude estimation | Bayesian chronological modelling (MCMC) | Analysed from the literature and resource arguments only; no experiment |

### Out of scope

- **Quantum sensing** (magnetometry, gravimetry, muon imaging). It may be the most useful near-term quantum
  technology for archaeology, but it is not an *algorithm*. It gets one paragraph in the discussion as a pointer.
- Quantum-inspired classical algorithms, except as baselines.
- New QAOA variants or mixer designs. Algorithm development on seriation stops here.
- Running on real hardware beyond what E9 already planned.

## 6. Case studies

**Case 1, seriation (existing).** Nine published datasets from four continents, n = 5–77. Key results to carry over:

- The objective matters more than the solver. On large sets the inertia objective (Zuni |τ_b| 0.85) beats the
  path optimum (0.22), and correspondence analysis is best on Zuni (0.95).
- Classical exact solvers and heuristics reach the optimum in milliseconds to seconds at every size tested.
- XY-QAOA concentrates probability on good orderings (enrichment up to 1,747× over random on Merzbach), but needs
  about 12,000–30,000 shots at n = 10.
- On the IBM Fez noise model, n = 4 circuits already give P(valid) = 0.

*To add:* a fault-tolerant resource estimate for Grover search over orderings compared with Held–Karp
(O(2ⁿn²)), giving the problem size, if any, at which a quantum approach could win.

**Case 2, archaeometric materials chemistry (new).** One small, well-defined system relevant to artefact
condition or dating, for example a copper-corrosion species or a pigment chromophore. Plan:

- a small-active-space VQE, run in simulation;
- a classical reference calculation on the same system;
- a fault-tolerant resource estimate for the active-space size where classical methods struggle.

Expected outcome: the most credible positive case, but only with fault tolerance.

**Case 3, artefact classification (new).** A quantum kernel or variational classifier against SVM and random
forest on one published composition dataset, with matched cross-validation. Expected outcome: no advantage. The
case shows the data-loading and dequantisation limits.

## 7. Deliverables

1. Scoping literature review of quantum computing in archaeology and cultural heritage, with a documented search
   protocol.
2. Task × algorithm usefulness matrix scored on C1–C5.
3. Three case studies with code and results in this folder, reusing `../qseriate` for Case 1.
4. Decision framework: a short flowchart, "Should you use a quantum computer for X?"
5. Manuscript.

## 8. Target venues (to decide)

In order of fit: *Journal of Computer Applications in Archaeology*; *Archaeometry* (fits Case 2); *Journal of
Archaeological Science* (as a perspective or review); *Digital Applications in Archaeology and Cultural Heritage*.
The venue sets the length and how much quantum background the paper must explain.

## 9. Work plan

| Step | Output | Depends on |
|---|---|---|
| 1 | This memo agreed | — |
| 2 | Literature scan and search protocol | 1 |
| 3 | Case 1 resource estimate | 1 |
| 4 | Case 2: system chosen, VQE + classical reference + resource estimate | 2 (choosing the system) |
| 5 | Case 3: dataset chosen, quantum vs classical classifiers | 1 |
| 6 | Usefulness matrix and decision framework | 2–5 |
| 7 | Manuscript draft | 6 |

Steps 3 and 5 can run in parallel with the literature scan.

## 10. Risks

- **Scope creep.** Cap the work at three case studies. Other tasks appear only in the matrix, argued from the
  literature.
- **Expertise gap in Case 2.** Quantum chemistry of corrosion or pigments needs domain care. Pick a system that
  already has published classical reference calculations, or find a chemistry co-author.
- **Thin literature.** Few papers may exist. Document the search so that the gap itself is a citable finding.
- **Looking like advocacy.** Keep strong classical baselines in every case and report null results plainly.

## 11. Open decisions

1. Paper title and author list. Working title: *"How useful are quantum algorithms for archaeology? A usefulness
   audit with three case studies."*
2. Target venue (Section 8).
3. Case 2 system and Case 3 dataset.
4. Whether quantum sensing stays out of scope or gets a short section of its own.
