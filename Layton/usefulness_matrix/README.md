# Usefulness matrix and decision framework

*2026-11-29 · Deliverables 2 and 4 of [`../scope_memo.md`](../scope_memo.md) · Data: `matrix.csv` · Code:
`matrix.py`*

The matrix brings the three case studies and the rapid review together into one judgement for each pairing of an
archaeological task with a quantum approach. Each pairing is rated on the five criteria of the scope memo:

- **F**: favourable to quantum computing;
- **N**: neutral or mixed;
- **U**: unfavourable.

![Usefulness matrix: ten archaeological task and quantum approach pairings rated on five criteria](fig_usefulness_matrix.png)

## Headline

1. **On current evidence none of the ten pairings is useful.** The two that come closest are fault-tolerant
   quantum chemistry: they beat exact classical methods, but no advantage over approximate methods (DMRG, selected CI)
   has been shown, so C1 and C2 are rated N (revised after review, 2026-12-02).
2. **Every near-term (NISQ) pairing is unfavourable on difficulty, speed-up and resources at once (C1–C3):**
   QAOA for seriation, VQE for chemistry, and quantum ML for classification. In each case a classical method gives
   the same or a better answer in milliseconds.
3. **The difference is the type of speed-up (C2).**
   - Optimisation and classification offer only heuristic or quadratic gains. A quadratic gain is too small to
     overcome the slowness of error-corrected gates at archaeological problem sizes (Case 1; Babbush et al., 2021).
   - Simulating correlated electrons offers polynomial cost where exact classical methods are combinatorial
     (Case 2).
4. **Archaeological payoff (C5) is never favourable.**
   - For seriation, the choice of objective matters more than how well it is optimised (Case 1).
   - For classification, the quantum model reaches the same groupings as the classical models (Case 3).
   - For chemistry, the benefit to conservation is indirect (Case 2).
5. **The most immediate effect of quantum computing on heritage is not an algorithm.** It is the threat to the
   cryptography that protects digital archives, which calls for migrating to post-quantum cryptography (Trček,
   2025; rapid review C1). Quantum *sensing* (magnetometry, gravimetry) is a separate technology outside this
   paper's scope, and may matter more for field archaeology than any algorithm.

## The matrix with reasons

| # | Task · approach (horizon) | C1 Classical difficulty | C2 Type of speed-up | C3 Resources | C4 Input/output | C5 Archaeological payoff | Verdict | Evidence |
|---|---|---|---|---|---|---|---|---|
| R1 | Seriation, path and linear · QAOA / Q-LNS (near-term) | **U** Exact DP solves n ≤ ~25; heuristics reach best-known in < 1 s | **U** Heuristic only | **U** P(valid) = 0 at n = 4 on a Fez noise model; 12k–30k shots at n = 10 | **N** Classical constants in; many shots out | **U** Objective matters more than solver | Not useful | Case 1 (E1–E14) |
| R2 | Seriation, path and linear · Grover (fault-tolerant) | **U** As R1 | **U** √(n!) grows faster than classical DP's 2ⁿ from n = 9 | **U** Never faster at any n | **F** Small input, one ordering out | **U** As R1 | Not useful | Case 1 estimate |
| R3 | Seriation, inertia (2-SUM) · Grover (fault-tolerant) | **N** Exact enumeration infeasible beyond n ≈ 17; heuristics < 1 s | **N** Quadratic over enumeration | **U** Wins only at n ≈ 16–19, with days to decades of runtime | **F** As R2 | **U** Exact optimum no more accurate than correspondence analysis | Not useful | Case 1 estimate |
| R4 | Other ordering and routing tasks · QAOA / hybrid (near-term) | **U** MILP solves small instances exactly and beat every heuristic | **U** Heuristic; authors disclaim an advantage | **U** Simulator, ≤ 20-qubit blocks, synthetic data | **N** Not assessed | **N** Logistics, not inference | Not useful on current evidence | Rapid review D5, D6 |
| R5 | Bayesian chronology · quantum Monte Carlo (fault-tolerant) | **U** Run routinely in desktop software | **N** At most quadratic (Montanaro, 2015) | **U** Quadratic speed-ups need very long runs to pay off | **N** Model and calibration curve must be built into the circuit | **U** Sampling precision rarely the limiting factor; more samples would not change the chronology | Unlikely to be useful | Literature only |
| R6 | Classifying composition or shape data · quantum kernels (near-term) | **U** LDA and logistic regression reach 0.82–0.96 in < 1 ms | **U** 4–8 qubits are classically simulable | **U** 1–7 M shots per fit; kernel values concentrate | **U** Circuit count grows with the square of the sample count | **U** Same groupings; never significantly better | Not useful | Case 3; D2, D3 |
| R7 | Image classification · hybrid quantum neural networks (near-term) | **U** Mature classical pipelines | **U** Small quantum layer inside a large classical network | **U** Simulated; +0.7–1.0 % F1 with no variance | **U** Amplitude encoding of images | **N** Not assessed | Not useful on current evidence | D1, D4 |
| R8 | Copper-chloride corrosion molecules, small active spaces · VQE (near-term) | **U** Exact CASCI < 0.2 s | **U** Can at best reach the exact active-space energy | **U** 5–36 M shots per energy; 268–1,422 two-qubit gates | **N** Classical Hamiltonian in; many shots out | **N** Misses most of the correlation energy | Not useful | Case 2 |
| R9 | Copper-chloride corrosion molecules, large active spaces · QPE (fault-tolerant) | **N** Exact CI infeasible beyond ~24 orbitals, but approximate methods not shown to fail | **N** Polynomial vs combinatorial only against exact methods | **N** 1.4k–5.1k logical qubits, 10⁹–10¹⁰ Toffolis, hours to days | **F** Small input, one energy out | **N** Indirect | **Not useful on current evidence (closest)** | Case 2; Lee et al. (2023) |
| R10 | Corrosion surfaces and solids · QPE, first quantization (fault-tolerant) | **N** Periodic correlated systems are hard, but approximate methods not shown to fail | **N** As R9 | **U** 2,292–38,598 logical qubits, 10¹³–10¹⁶ T gates | **F** Small input | **N** Indirect | **Not useful on current evidence (closest)** | A1 (Nguyen et al., 2026) |

Ratings R4, R5 and R7 rest on the literature only (no case study here), so they are less certain than the others.

## Decision framework: "Should I use a quantum computer for this archaeological problem?"

```mermaid
flowchart TD
    A[An archaeological computing problem] --> B{"Q1. Do classical methods (exact,<br>heuristic or approximate) already give<br>good enough answers at your size?"}
    B -- Yes --> X1[Use classical methods]
    B -- No --> C{"Q2. Would a better answer change<br>the archaeological interpretation<br>or a conservation decision?"}
    C -- No --> X2["Use classical methods; improve<br>the model or the data instead"]
    C -- Yes --> D{"Q3. Is there a known<br>better-than-quadratic quantum<br>speed-up for this problem class?"}
    D -- "No: heuristic (QAOA, VQE, QML)<br>or quadratic (Grover, Monte Carlo)" --> X3["Not useful in the foreseeable future;<br>overheads swamp quadratic gains"]
    D -- "Yes: e.g. simulating<br>correlated electrons" --> E{"Q4. Is the input small and<br>classical (constants, integrals)<br>rather than a large dataset?"}
    E -- No --> X4["Data loading likely removes<br>the advantage"]
    E -- Yes --> F{"Q5. Does it need fault tolerance?<br>(nearly always yes)"}
    F -- Yes --> X5["Plausible long-term candidate:<br>commission a resource estimate<br>and compare with the best<br>approximate classical method"]
    F -- No --> X6["Check the claim very carefully:<br>no such case found here"]
```

The same questions in words:
1. **Is it actually hard?** Try exact solvers, standard heuristics and approximate methods at your real problem size
   first. In Cases 1–3 they always won.
2. **Does accuracy matter archaeologically?** If the interpretation is limited by the data or the model (Case 1's
   choice of objective, for example), a better solver does not help.
3. **What kind of speed-up?** Heuristic or quadratic speed-ups do not survive error-correction overheads at these
   sizes. Only problems with a super-quadratic separation are candidates, and that means quantum simulation of
   correlated electrons.
4. **Is the input small?** Quantum computers are slow at loading large classical datasets.
5. **When?** All credible cases need fault-tolerant machines with thousands of logical qubits.

## Checklist for judging a claimed quantum advantage in archaeology

These are the controls whose absence kept recurring in the rapid review (`../lit_scan/fulltext_appraisal.md`). A
convincing study should report all of them.

- [ ] A **majority-class or chance baseline** (missing in D2)
- [ ] **Strong, tuned classical baselines** with the **same tuning budget** as the quantum model (missing in D3, D4)
- [ ] An **exact or best-known classical optimum** for optimisation tasks (present but beaten in D6)
- [ ] **Classical replacements of matching size** for any quantum layer (missing in D4, D6)
- [ ] **Repeated cross-validation or several seeds**, with uncertainty and a significance test (missing in D4)
- [ ] **No tuning on the test set** (D4 reports the best test-set result)
- [ ] **Finite shots and noise**, or at least a shot budget (missing in all four full texts)
- [ ] **Hardware or noise-model runs**, or a resource estimate for scale
- [ ] A statement of whether the quantum part is **classically simulable**
- [ ] **Public code and data**

## References (all checked against Crossref or arXiv on 2026-11-29)

- Babbush, R., McClean, J. R., Newman, M., Gidney, C., Boixo, S., & Neven, H. (2021). Focus beyond quadratic speedups for error-corrected quantum advantage. *PRX Quantum, 2*, 010103. https://doi.org/10.1103/PRXQuantum.2.010103
- Bronk Ramsey, C. (2009). Bayesian analysis of radiocarbon dates. *Radiocarbon, 51*(1), 337–360. https://doi.org/10.1017/S0033822200033865
- Lee, S., Lee, J., Zhai, H., Tong, Y., Dalzell, A. M., Kumar, A., … Chan, G. K.-L. (2023). Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry. *Nature Communications, 14*, 1952. https://doi.org/10.1038/s41467-023-37587-6
- Montanaro, A. (2015). Quantum speedup of Monte Carlo methods. *Proceedings of the Royal Society A, 471*, 20150301. https://doi.org/10.1098/rspa.2015.0301
- Nguyen, N., Watts, T. W., Link, B., Williams, K. S., Sanders, Y. R., Elman, S. J., … Holmes, A. (2026). Quantum computing for corrosion simulation: Workflow and resource analysis. *npj Quantum Information*. https://doi.org/10.1038/s41534-025-01171-1
- Slattery, L., Shaydulin, R., Chakrabarti, S., Pistoia, M., et al. (2023). Numerical evidence against advantage with quantum fidelity kernels on classical data. *Physical Review A, 107*, 062417. https://doi.org/10.1103/PhysRevA.107.062417
- Trček, D. (2025). Heritage preservation in quantum computing era – reference procedures. *npj Heritage Science*. https://doi.org/10.1038/s40494-025-01782-z

Also relevant: Aaronson, S. (2015). Read the fine print. *Nature Physics, 11*, 291–293.
https://doi.org/10.1038/nphys3272. This is the standard reference for the data-loading caveat (Q4). It is not yet
used in the text above; add it where Q4 is discussed in the manuscript.

As in the case-study write-ups, some co-author names (Babbush et al. 2021; Lee et al. 2023; Slattery et al. 2023)
were completed from memory and need checking before submission.
