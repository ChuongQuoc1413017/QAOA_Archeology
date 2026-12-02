# Full-text appraisal of key studies (D2, D3, D4, D6)

*2026-11-29 · Companion to [`rapid_review.md`](rapid_review.md) · One reviewer, AI-assisted*

**Source texts.** Captured from the publishers' open-access HTML pages in the built-in browser.
- I checked key numbers and quotes against the captured text.
- Table bodies did not come through in any capture.
- D3 is cut off partway through §3.4.3, and D6 partway through §4.4.
- Every "not stated" below gives the sections that were checked.

**D2.** Read from the PDF the author downloaded (`fulltext/ssrn-6329483.pdf`, 27 pages), with text extracted using
macOS PDFKit.

**D1 not retrieved.** Guingo et al. (2026) is paywalled on ScienceDirect, and the author could not download it. No
open preprint turned up (arXiv author search for "Guingo", 2026-11-29). Options:
- ask the corresponding author for a copy (Renato Portugal is the senior author);
- request it through the library's interlibrary loan.

Until then, D1 stays **metadata only**.

**Labels.** Items marked *reader-inferred* are untested inferences by the reviewer, not statements by the authors.

---

## D3 · Alviz-Meza, Valencia-Arias, Díaz & Rojas-Flores (2026), *Quantum Reports* 8(3), 58

**Read scope:** sections §1–§3.4.3 (text cut off there; tables not captured).

| Aspect | Finding |
|---|---|
| Task and data | Unsupervised clustering of Andean lead-isotope ratios for provenance. 1,522 analyses compiled from published studies (Peru, Bolivia, Chile, Argentina, Ecuador). 3 features: the ²⁰⁶, ²⁰⁷ and ²⁰⁸Pb/²⁰⁴Pb ratios. (§2.1, §2.3) |
| Quantum method | Fidelity kernel from a Qiskit `PauliFeatureMap` (3 qubits, 1 repetition, Z + ZZ terms, full entanglement), inputs scaled to [0, π], then K-means on the kernel matrix. No trainable quantum parameters. (§2.5) |
| Platform | Exact statevector simulation on a Colab CPU. "No GPU acceleration or quantum hardware was used." No shot noise or hardware errors. (§2.6, §2.7) |
| Baselines | K-means (two scalers), Gaussian mixture model, Ward clustering, and RBF-kernel K-means with a tuned bandwidth. (§2.4, §3.2) |
| Result | Silhouette **0.490 (quantum kernel, k = 2) vs 0.369 (best RBF)**. The RBF kernel is better on the Davies–Bouldin and Calinski–Harabasz scores. The k = 2 clusters do not differ in longitude (t = 0.89, p = 0.38). (§3.2, §3.3.1) |
| Authors' claim | The quantum kernel is competitive with, and on silhouette slightly better than, a tuned classical kernel, "without claiming a general advantage". The study is "a computational benchmark rather than evidence of quantum advantage". (§3.2, §2.7) |
| Runtime | No timings (checked §2.5.3, §2.6, §3.1–§3.4.3) |
| Code and data | The data are in the Supplementary Materials. A code statement does not appear in the captured text, because it is cut off. |

**Method weaknesses** (empirical study; read: §1–§3.4.3)
- The search effort was not the same for both methods. The quantum branch was screened over scaler, PCA, depth and
  k, while the RBF control saw only StandardScaler input, not the [0, π] scaling. If the scaling helps, the credit
  goes to the quantum kernel by mistake. *[reader-inferred]*
- Silhouette tends to favour small k. Comparing quantum at k = 2 against classical baselines whose best k was 3 makes
  the gap look bigger than it is. *[reader-inferred]*
- The space in which silhouette was computed is not stated for either method (checked §2.5.4, §2.5.5, §3.2). If the
  two methods were scored in different spaces, the comparison is not like-for-like. *[reader-inferred]*
- The quantum partition used one K-means seed, so its variance is unknown. *[author-acknowledged in part, §2.5.5:
  "fixed reference"; reader-inferred that this hides initialisation variance]*
- A 3-qubit, depth-1 kernel is trivial to compute classically, so no speed-up is possible by design.
  *[author-acknowledged, §2.7]*

**For the project:** this is the closest existing analogue to Case 3 (archaeometric compositional data). It supports
the expectation of "no practical advantage" and shows the preprocessing and model-selection traps a fair benchmark
must avoid.

---

## D4 · Fan, Wang, Zhao & Zhou (2026), *npj Heritage Science* 14, 160

**Read scope:** full text (table bodies not captured).

| Aspect | Finding |
|---|---|
| Task and data | Supervised classification of museum-object images with their captions. Two datasets built by the authors from the Palace Museum digital collections: 1,902 image–caption pairs (5 classes) and 2,093 textile pairs (4 classes). Split 8:2 train/test. (Results, "Multimodal CH datasets") |
| Quantum method | Classical front end (VGG19 image features, BERT text features, cross-modal attention, fully connected layers), then amplitude encoding into a two-stage parameterised circuit, read out with Pauli-Z. Best settings: 10 qubits / 7 layers (first dataset) and 8 qubits / 9 layers (textiles). Trainable quantum parameter count and shots not stated (checked Methods, Experimental environment, Analysis on parameters). |
| Platform | PennyLane 0.38 simulator on an RTX 4070 Ti GPU. Training noiseless. A separate noise test reports state fidelity, not accuracy. |
| Baselines | CNN, ResNet, BERT, MulT, EF-LSTM, LF-LSTM, and a quantum baseline (QFNN). Tuning and size matching not stated. The ablation includes a "solely classical" variant, but its size is not stated. |
| Result | F1 **+1.02 % over MulT** (first dataset) and **+0.74 % over the runner-up** (textiles). No seeds, standard deviations or significance tests (checked Experimental environment, Overall results, Ablation). |
| Authors' claim | The gain is "attributable to the integration of quantum advantages", and quantum computing is "a new road to Rome" for heritage tasks. Limits they acknowledge: simulation only, NISQ constraints, longer runtime (Discussion). |
| Code and data | Code "available upon reasonable request"; datasets not public (licensing) |

**Method weaknesses** (empirical study; read: full text)
- The reported results are "the optimal performance on the testing set", and the circuit settings (qubits, layers,
  step) were tuned on that same split. With about 380–420 test items, this alone could produce gains under 2 % F1.
  *[author-stated design, Experimental environment; that it inflates the gains is reader-inferred]*
- One split with no repeats, so the 0.74–1.02 % differences have no uncertainty attached. *[reader-inferred]*
- An 8–10-qubit readout sits after large trainable classical layers. Without a classical layer of matching size in
  its place, the gain cannot be credited to the quantum part. *[reader-inferred]*

**For the project:** this is the strongest pro-advantage claim in the corpus. On the evidence in the paper, the
claimed advantage has not been shown. It is a useful case for the paper's discussion of evaluation standards.

---

## D6 · Wang & Ha (2026), *Discover Computing* 29, 837

**Read scope:** §1–§4.4 (text cut off there; tables not captured).

| Aspect | Finding |
|---|---|
| Task and data | Matching tourists to scenic spots and intangible-heritage projects under capacity limits. Five **synthetic** instances (100–2,000 tourists). The full problem needs 1,075–36,960 logical qubits. (§2.1, §3.1, §3.2.3) |
| Quantum method | QUBO with slack variables. QAOA (depth p = 4–8) runs on blocks of 4 or fewer tourists (20 or fewer qubits) starting from a feasible solution. Then a 10-qubit quantum-walk search over 32 or fewer stored candidates, whose marked candidates are computed classically. 1,024 shots; COBYLA optimiser. (§2.2–§2.4, §3.2.1) |
| Platform | Qiskit AerSimulator, matrix-product-state method, CPU. Noise model not stated (checked §3.2.1–§3.2.3). |
| Baselines | Simulated annealing on the QUBO, tabu search, a genetic algorithm, and QAOA alone, all tuned by the same 18-configuration pilot. Equal wall-clock caps. Exact MILP on the two smallest instances. (§3.2.2–§3.2.3) |
| Result | Normalised objective 0.918 ± 0.013 to 0.869 ± 0.022 over 20 seeds, ahead of SA, tabu and GA (+0.061 to +0.094 on the largest instance). **The exact MILP beats every method**: the hybrid's gap to the optimum is 1.71 % and 2.16 % on the smallest two instances. (Abstract, §4.1) |
| Authors' claim | The results "do not establish coherent exploration of the complete QUBO space or a quantum-complexity advantage". The method is "rather than an end-to-end coherent quantum algorithm". (§2.4) |
| Code and data | Not in the captured text (cut off before the declarations) |

**Method weaknesses** (empirical study; read: §1–§4.4)
- The quantum-walk stage marks candidates whose energies are already computed classically, over 32 or fewer stored
  candidates. A classical "pick the best of 32" step would do the same job, and there is no such ablation.
  *[reader-inferred]*
- Each QAOA block has 20 qubits or fewer and could be solved exactly by enumeration; no classical block-exact
  baseline is reported. *[reader-inferred]*
- SA, tabu and GA were "implemented in Python and executed sequentially", while the simulator is compiled code.
  Equal wall-clock caps therefore favour the quantum path. *[author-stated setup, §3.2.3; that it biases the result
  is reader-inferred]*
- The instances and utility scores are synthetic, so nothing is validated on real heritage data.
  *[author-stated, §3.1]*

**For the project:** this has the same structure as the project's own Q-LNS (QAOA on small windows inside a
classical local search). Case 1 already includes the controls this paper lacks: exact solving of each window,
random-window search, and classical window heuristics (E6, E7). This is a concrete point of difference to state in
the paper.

---

## D2 · Kayıkcı, Çokay Kepçe, Özden Gerçeker & Barceló (2026), *SSRN* preprint 6329483 (not peer reviewed)

**Read scope:** full text, PDF pages 1–27. Figures were read only through their captions and in-text values.

| Aspect | Finding |
|---|---|
| Task and data | Predicting vessel form (bowl, plate or cup) of Sagalassos Red Slip Ware sherds from Perge, using 2 numeric features: rim diameter and wall thickness. 949 of 1,471 sherds have both measurements. The classes are imbalanced: 464 bowls (48.9 %), 304 plates (32.0 %), 181 cups (19.1 %). (Abstract; §2; lines 327–331 of the preprint) |
| Quantum method | Qiskit quantum support vector classifier (QSVC) with a `ZZFeatureMap` on "two-dimensional input", so about 2 qubits; inputs scaled to [−1, 1]. Feature-map depth and the multi-class strategy are not stated (checked §2.3.2, §3.2.2). (§2.3.2) |
| Platform | Qiskit AerSimulator with "1024 shots per circuit". Noise not stated, so presumably none (checked §2.3.2, §3.2.2). |
| Classical baselines | 12 or more scikit-learn models plus XGBoost, LightGBM and a stacking ensemble, all with seed 42, 5-fold cross-validation repeated 5 times, and an 80/20 split. (§2.3.1) |
| Result | Best classical model: **decision tree, 72.63 %** accuracy; most other models 67.9–71.6 %. **QSVC: 52.11 %**, with 92 % recall on bowls and weak performance on cups and plates. QSVC accuracy rose with sample size: 37.50 % (100 samples), 45.00 % (200), 52.11 % (949). (§3.2.1, §3.2.2, Conclusions) |
| Authors' claim | The quantum model shows "lower accuracy (52.11%) than classical methods" but has "potential" for the future. The authors call it "one of the first applications of quantum computing to archaeological ceramic classification". Limits they acknowledge: few qubits, simulation only, difficulty encoding the data, a performance ceiling of about 52 %. (§3.2.2, Conclusions) |
| Runtime | Not reported (checked §2.3, §3.2) |
| Code and data | No code or data availability statement found (searched the full text for "availab", "github" and "supplement") |

**Method weaknesses** (empirical study; read: full text)
- **The quantum model barely beats always guessing "bowl".** That trivial classifier scores 48.9 %, the QSVC scores
  52.11 %, and the QSVC's bowl recall is 92 %. Together these suggest it mostly predicts the majority class. The paper
  does not compare against a majority-class or chance baseline (checked §2.3, §3.2). *[reader-inferred]*
- The classical models were scored with repeated 5-fold cross-validation, but it is not stated whether the 52.11 %
  QSVC figure used the same protocol (checked §2.3.2, §3.2.2). If it came from a single split, the two numbers are
  not comparable. *[reader-inferred]*
- With 2 input features and about 2 qubits, any quantum kernel here is trivial to compute classically. A classical
  SVM using the same kernel geometry would show whether the shortfall comes from the quantum model or from its
  setup. No such control is reported. *[reader-inferred]*
- The "improvement with more data" (37.5 % → 52.1 %) mixes a change in sample size with changes to the circuit and
  encoding made between runs ("As we refined our quantum circuit design…", §3.2.2), so it is not a clean scaling
  result. *[author-acknowledged sequence, §3.2.2; that it confounds the trend is reader-inferred]*

**For the project:** this is the only study with a real archaeological dataset and a broad classical baseline
suite. It gives the clearest negative result in the corpus (a 20.5-point gap to the decision tree). It also shows
why Case 3 needs majority-class and same-kernel classical controls.

---

## Cross-study pattern (D2, D3, D4, D6)

1. **Simulation only.** No study uses real hardware or reports a noisy accuracy result.
2. **The quantum part is small:** about 2–10 qubits, or at most 20 per block, and always classically simulable.
3. **Where classical models are strong, they win.**
   - D2: a decision tree beats the quantum model by 20.5 points of accuracy, and the quantum model is barely above
     always guessing the majority class.
   - The claimed gains elsewhere are small or depend on the metric: a +0.121 silhouette at one k only (D3); +0.7–1.0 %
     F1 with no variance (D4); +0.06–0.09 normalised objective against Python heuristics, with the exact solver better
     still (D6).
4. **Three of four author teams do not claim a quantum advantage** (D2, D3 and D6 disclaim it or report a deficit).
   D4 claims one, without the controls that would support it.
5. **Recurring missing controls:**
   - chance or majority-class baselines;
   - classical replacements of matched size;
   - the same tuning effort for every method;
   - exact or strong classical solvers;
   - variance across seeds;
   - hardware or noisy runs.

   These are the controls a usefulness audit should require. They map onto criteria C1–C5 in the scope memo.
