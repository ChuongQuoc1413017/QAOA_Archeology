# Case 3 · Quantum-kernel classification of archaeological finds

*2026-11-29 · Code: `qkernel.py`, `benchmark.py`, `sensitivity_bandwidth.py`, `classical_likeness.py`,
`make_figure.py` · Results: `results/` · Supports scope memo §6, Case 3*

## Question

Under a fair protocol, does a quantum-kernel classifier sort archaeological finds (by provenance, production site or
vessel form) better than standard classical classifiers? And what would it cost to run on quantum hardware?

The rapid review found that published quantum-ML studies in archaeology lacked the controls needed to answer this
(see `../lit_scan/fulltext_appraisal.md`). In particular, they had no majority-class baseline, no equal tuning
effort and no repeated evaluation. This case adds those controls.

## Answer

**No advantage on any task.**
- The quantum-kernel SVM is never significantly better than a classical model.
- With its pre-specified search grid, it matches the classical models on two tasks and is significantly worse on
  the third (TRB vessel form).
- Once its bandwidth grid is extended, it catches up on that task too. Even then, it only matches the classical
  RBF-SVM and logistic regression; it does not beat them.
- On quantum hardware, one model fit would need about 1–7 million circuit runs. The classical models fit in under
  1 ms.

| Task | n | Classes | Majority class | Best classical | RBF-SVM | Quantum kernel (pre-specified grid) | Quantum kernel (extended grid) | Quantum kernel with 1,024 shots |
|---|---|---|---|---|---|---|---|---|
| Romano-British pottery → region | 48 | 3 | 0.333 | 0.964 (LDA, RBF-SVM, k-NN) | 0.964 | 0.950 | 0.950 | 0.952 |
| Romano-British glass → furnace site | 105 | 2 | 0.500 | 0.896 (LDA) | 0.893 | 0.876 | 0.882 | 0.868 |
| TRB vessels → form | 118 | 3 | 0.333 | 0.870 (logistic regression) | 0.841 | **0.724** | 0.857 | 0.673 |

The table shows balanced accuracy, averaged over 50 test folds (fold standard deviations 0.05–0.11 are in
`results/summary.csv`).

**Statistical tests.** These compare the quantum kernel with RBF-SVM using the corrected resampled t-test on 50
paired folds (Nadeau & Bengio, 2003).

| Task | Pre-specified grid | Extended grid |
|---|---|---|
| Pottery → region | −0.014 (p = 0.55) | −0.014 (p = 0.55) |
| Glass → site | −0.016 (p = 0.63) | −0.011 (p = 0.71) |
| TRB → form | −0.117 (p = 0.048) | +0.016 (p = 0.75) |

With the pre-specified grid, the quantum kernel is also worse than logistic regression on TRB form (−0.146,
p = 0.008). It is significantly better than the majority-class baseline on every task (p < 10⁻¹¹).

![Balanced accuracy of classical and quantum-kernel classifiers on three archaeological tasks](results/fig_case3.png)

### What happened with the bandwidth

- **With the pre-specified grid,** the quantum kernel chose the smallest bandwidth on offer (s = 0.1) in 146 of the
  150 folds, and 4 qubits in 149. In other words, it sat on the edge of its search space.
- **With the grid extended down to s = 0.01** (`sensitivity_bandwidth.py`):
  - TRB form rose from 0.724 to 0.857. The pre-specified-grid deficit on TRB was therefore a tuning-range artefact,
    not a property of quantum kernels.
  - The other two tasks hardly changed.
  - The tuning chose s ≤ 0.025 in most folds (31–37 of 50 at s = 0.01 on pottery and TRB). So the optimum may lie
    lower still.
- **It is not a Gaussian kernel in disguise.** At the chosen bandwidths, its Gram matrix correlates only 0.41–0.91
  with the best-matching Gaussian kernel (`results/classical_likeness.csv`). This is because the feature map's pair
  terms carry a large constant phase, (π − xⱼ)(π − xₖ) ≈ π² at small inputs. So it is a genuinely different kernel
  that still brings no gain.
- **It concentrates.** At s = 1 with 8 qubits, the average off-diagonal kernel value is only 0.006–0.007, so all
  pairs look almost equally dissimilar. Resolving one standard deviation of the kernel values then needs 36–144
  shots per entry (`results/concentration.csv`). This is the concentration problem described by Thanasilp et al.
  (2024), and it is why small bandwidths are needed (Shaydulin & Wild, 2022).
- **Fairness caveat:** the extended grid gives the quantum kernel *more* tuning than the classical models had, so
  "matches classical" is, if anything, generous to it.

### Cost of running on hardware (C3–C4)

| Task | Training set | Kernel circuits per fit | Shots per fit (1,024 per circuit) | Shots including tuning (×24) | RBF-SVM fit + predict |
|---|---|---|---|---|---|
| Pottery → region | 38 | 1,083 | 1.1 × 10⁶ | 2.7 × 10⁷ | 0.36 ms |
| Glass → site | 84 | 5,250 | 5.4 × 10⁶ | 1.3 × 10⁸ | 0.44 ms |
| TRB → form | 94 | 6,627 | 6.8 × 10⁶ | 1.6 × 10⁸ | 0.57 ms |

- The number of kernel circuits grows with the square of the number of samples.
- Finite shots cost accuracy: on TRB form, 1,024 shots dropped the score from 0.724 to 0.673, though this is not
  significant (p = 0.19).
- All circuits used here have 4–8 qubits, so they can be simulated exactly on a laptop in milliseconds. Running them
  on quantum hardware cannot give a speed-up.

### What this means for the paper (criteria C1–C5)

- **C1, classical difficulty.** Classifying composition and shape data with roughly 50–120 samples and up to 16
  features is easy classically. LDA, which archaeometry has used for decades, is at or near the top on all three
  tasks.
- **C2, type of speedup.** None is possible. The circuits are small enough to simulate exactly, and this matches
  published numerical evidence against an advantage for fidelity kernels on classical data (Slattery et al., 2023).
- **C3/C4, resources and input/output.** Millions of shots per fit, against under a millisecond for the classical
  models.
- **C5, archaeological payoff.** None: the quantum model reaches at best the same groupings as the classical models.
- **For the literature:** this is the controlled benchmark that D2–D4 in the rapid review lacked. Run under equal
  conditions, the quantum kernel neither reproduces the claimed gain of D4 nor falls as far behind as D2's model did.
  Most of the gaps reported in those papers likely come from how they were evaluated, not from the method.

## Method

- **Data** (archdata 1.2-1):
  - RBPottery: 48 sherds, 9 oxides, region as the label (Tubb et al., 1980).
  - RBGlass1: 105 fragments, 11 elements, furnace site as the label (Jackson, 1992, via Baxter, 1994).
  - TRBPottery: 118 vessels, 16 non-constant landmark coordinates, form as the label (Madsen, 1988).
  - We used Region rather than Kiln for RBPottery because one kiln has only 2 samples, too few for stratified 5-fold
    cross-validation.
- **Preprocessing,** fitted on training folds only:
  - compositions are log-transformed as log(x + c), where c is half the smallest positive value in each column
    (glass contains zeros);
  - then standardised and reduced by PCA to q ∈ {4, 8} components, with q tuned in the inner loop for every model;
  - for the quantum kernel only, the components are rescaled to [0, π] using the training range and multiplied by a
    bandwidth s.
- **Quantum kernel:** ZZ feature map (Havlíček et al., 2019) with 2 layers, one qubit per component, fidelity kernel
  |⟨ψ(x)|ψ(y)⟩|², and an SVM on the precomputed kernel.
  - Exact statevector simulation (`qkernel.py`), checked against a PennyLane circuit built gate by gate (max error
    about 10⁻¹⁵).
  - The shot-noise version draws binomial estimates of each entry, then projects the training kernel onto positive
    semidefinite matrices.
- **Classical models:** majority class, LDA, logistic regression, k-NN, random forest and RBF-SVM. Class weights
  were balanced where the model supports it.
- **Protocol:**
  - outer loop: stratified 5-fold cross-validation repeated 10 times (seed 2026);
  - inner loop: stratified 3-fold cross-validation, choosing hyperparameters by balanced accuracy;
  - search budgets: quantum kernel 2 × 16 configurations (C × s, times q), RBF-SVM 2 × 20;
  - tests: corrected resampled t-test (Nadeau & Bengio, 2003).

### Limits
- The datasets are small (48–118 items) and are teaching datasets. They are typical of archaeometric studies, but a
  harder, larger problem (for example multi-site provenance with dozens of classes) could behave differently.
- We tested one feature map (ZZ, 2 layers) and one quantum model family (fidelity-kernel SVM). Variational
  classifiers are a kind of kernel method (Schuld, 2021) and are not expected to change the picture, but they were
  not run. Projected quantum kernels were not tested either.
- The shot noise is ideal binomial sampling, with no hardware gate noise, so it is optimistic for the quantum
  model.
- The extended-grid optimum sits on the grid edge (s = 0.01) for pottery and TRB.

## Reproduce

```bash
cd Layton/case3_qml
python qkernel.py                  # checks the simulator against PennyLane
python benchmark.py                # main nested-CV benchmark (~5 min)
python sensitivity_bandwidth.py    # extended bandwidth grid for the quantum kernel (~1 min)
python classical_likeness.py       # quantum vs best-matching Gaussian kernel
python make_figure.py
```

## References (checked against Crossref and arXiv on 2026-11-29 unless noted)

- Baxter, M. J. (1994). *Exploratory multivariate analysis in archaeology*. Edinburgh University Press. *(dataset source; from the archdata documentation)*
- Carlson, D. L. (2017). *Quantitative methods in archaeology using R*. Cambridge University Press. *(archdata documentation)*
- Havlíček, V., Córcoles, A. D., Temme, K., Harrow, A. W., Kandala, A., Chow, J. M., & Gambetta, J. M. (2019). Supervised learning with quantum-enhanced feature spaces. *Nature, 567*, 209–212. https://doi.org/10.1038/s41586-019-0980-2
- Jackson, C. M. (1992). *A compositional analysis of Roman and early post-Roman glass …* (PhD thesis, University of Bradford). *(from the archdata documentation)*
- Madsen, T. (1988). Multivariate statistics and archaeology. In T. Madsen (Ed.), *Multivariate archaeology* (pp. 7–28). *(from the archdata documentation)*
- Nadeau, C., & Bengio, Y. (2003). Inference for the generalization error. *Machine Learning, 52*, 239–281. https://doi.org/10.1023/A:1024068626366
- Schuld, M. (2021). Supervised quantum machine learning models are kernel methods. *arXiv:2101.11020*.
- Shaydulin, R., & Wild, S. M. (2022). Importance of kernel bandwidth in quantum machine learning. *Physical Review A, 106*, 042407. https://doi.org/10.1103/PhysRevA.106.042407
- Slattery, L., Shaydulin, R., Chakrabarti, S., Pistoia, M., et al. (2023). Numerical evidence against advantage with quantum fidelity kernels on classical data. *Physical Review A, 107*, 062417. https://doi.org/10.1103/PhysRevA.107.062417
- Thanasilp, S., Wang, S., Cerezo, M., & Holmes, Z. (2024). Exponential concentration in quantum kernel methods. *Nature Communications, 15*. https://doi.org/10.1038/s41467-024-49287-w
- Tubb, A., Parker, A. J., & Nickless, G. (1980). The analysis of Romano-British pottery by atomic absorption spectrophotometry. *Archaeometry, 22*, 153–171. https://doi.org/10.1111/j.1475-4754.1980.tb00939.x

Havlíček et al.'s last three authors and Slattery et al.'s full author list were not in the metadata retrieved, and
the arXiv number for Schuld (2021) was not re-checked. Confirm these before submission.
