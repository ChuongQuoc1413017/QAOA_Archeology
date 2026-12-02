# How useful are quantum algorithms for archaeology? A usefulness audit with three case studies

**Quoc Chuong Nguyen**^1,2^

^1^ Institute of Fundamental and Applied Sciences, Duy Tan University, Ho Chi Minh City 700000, Vietnam
^2^ Faculty of Natural Sciences, Duy Tan University, Da Nang 550000, Vietnam

Corresponding author: Quoc Chuong Nguyen

---

## Abstract

Quantum computing has begun to appear in heritage research, but archaeologists have no way to judge whether a
proposed application could ever outperform classical methods. This paper audits that question.

It combines three sources of evidence:
- a rapid review of the published applications;
- three case studies with strong classical baselines;
- a usefulness matrix that rates ten pairings of an archaeological task with a quantum approach on five criteria.

The criteria are classical difficulty, type of speed-up, resources, input and output cost, and archaeological payoff.

The review found eight applied studies, seven of them from 2025–2026. All ran on simulators with 2–10 qubits, and
none showed a controlled advantage.

In Case 1, seriation, classical exact and heuristic solvers reached their solutions in seconds. QAOA produced
no valid ordering at four assemblages on a hardware noise model. Fault-tolerant Grover
search was never faster than dynamic programming. A better optimum also did not give a better chronology than
correspondence analysis.

In Case 3, quantum-kernel classification of pottery, glass and vessel-shape data was never significantly better than
classical models and needed millions of circuit runs per fit.

In Case 2, bronze-disease chemistry, near-term variational methods added nothing. Fault-tolerant phase estimation
would, however, reach active spaces beyond exact classical methods in hours to days on about 1,400–5,100 logical
qubits.

Only fault-tolerant simulation of correlated chemistry is rated conditionally useful, and its archaeological payoff
is indirect. We give a decision flowchart and a reporting checklist for judging future claims.

**Keywords:** quantum computing · seriation · archaeometry · machine learning · corrosion · method evaluation

---

## 1 Introduction

Quantum computing has started to appear in archaeological and heritage research. A search of the literature to
November 2026 (Section 3.1) found eight studies that apply or propose a quantum algorithm for an archaeological or
heritage problem. Seven of them were published in 2025 or 2026. The tasks are already varied:
- classifying artefact images (Guingo et al. 2026);
- assigning pottery to vessel classes (Kayıkcı et al. 2026);
- clustering lead-isotope data by provenance (Alviz-Meza et al. 2026);
- recognising heritage images from pictures and captions (Fan et al. 2026);
- planning visitor routes and tourism (Chiatto et al. 2025; Wang and Ha 2026).

Some of these papers report that the quantum model beats its classical baselines. For a reader without training in
quantum information, such claims are hard to judge. The vocabulary is unfamiliar, the hardware is changing fast, and
real progress and promotion look much alike from outside the field (Hoefler et al. 2023).

Archaeology has been here before. Each new computational method, from multivariate statistics to deep learning, has
needed a period of critical testing before its proper uses became clear. Machine learning is the most recent example:
its arrival in archaeology brought both real gains and a need to ask what the methods add to archaeological reasoning
(Bickler 2021). Digital archaeology has also argued for reflecting on its own tools (Huggett 2015) and for
computational work that others can reproduce and check (Marwick 2017). For quantum computing, that testing has not
started. Our search found no review, benchmark or evaluation framework written for archaeologists. The only
review-style heritage paper concerns a different issue: the threat quantum computers pose to the cryptography that
protects digital archives (Trček 2025).

This paper supplies that evaluation. It asks:

> For which archaeological computational problems could quantum algorithms plausibly beat the best classical methods,
> under what resource assumptions, and would a better solution change the archaeological interpretation?

The question breaks into four parts:
- **mapping:** which archaeological tasks fit which quantum algorithm families;
- **evidence:** how quantum and strong classical approaches compare, on today's devices and on future error-corrected
  machines;
- **payoff:** whether a better answer improves the archaeology;
- **guidance:** how an archaeologist can judge a new claim.

The paper makes four contributions:
1. to our knowledge, the first review of quantum algorithms applied to archaeology and heritage, with a critical reading of the main
   studies;
2. three case studies, each in a different algorithm family, all benchmarked against strong classical methods:
   - seriation by quantum optimisation;
   - corrosion chemistry by quantum simulation;
   - classification of finds by quantum machine learning;
3. a usefulness matrix with written rating rules and an explicit rule for reaching each verdict;
4. a decision flowchart and a reporting checklist.

We treat this as an audit, not an advocacy piece. A null result counts as a finding, and we state where our choices
favour the quantum side.

The answer, in brief: whether quantum computing is useful to archaeology depends little on how many qubits a machine
has. It depends on two things:
- whether the problem admits a better-than-quadratic quantum speed-up at the sizes archaeologists actually work with;
- whether a better answer would change an archaeological conclusion.

Only fault-tolerant simulation of strongly correlated chemistry passes the first test, and none of the pairings we
examined passes the second directly.

## 2 Background

### 2.1 Four algorithm families and their archaeological counterparts

A quantum computer manipulates qubits, which can hold superpositions of 0 and 1 and can be entangled with one
another. An algorithm can be faster than any classical method only if it exploits these features in a way that
classical computers cannot efficiently imitate. How much faster depends on the problem. For an archaeologist, the
most useful way to sort quantum algorithms is by the kind of speed-up they offer and the kind of machine they need.

Today's devices are often called NISQ machines (noisy intermediate-scale quantum; Preskill 2018). They have tens to
hundreds of qubits whose errors are not corrected, so only shallow circuits run reliably. Future fault-tolerant
machines would correct errors by encoding each logical qubit in many physical qubits. That would allow long
computations, but each logical operation would be slow, at around 1–100 µs, compared with about a nanosecond for a
classical operation (Babbush et al. 2021).

We consider four families.

**Combinatorial optimisation.** Several archaeological problems ask for the best ordering or assignment under a cost
function:
- seriation of assemblages (Petrie 1899; Robinson 1951; O'Brien and Lyman 1999);
- ordering units in a stratigraphic sequence;
- refitting fragments;
- routing surveys.

Two quantum approaches apply:
- **NISQ heuristics.** The quantum approximate optimisation algorithm (QAOA; Farhi et al. 2014) and quantum
  annealing encode the cost in a quantum circuit or Hamiltonian and sample low-cost solutions. They have no
  guaranteed speed-up.
- **Grover search** (Grover 1996) and its minimum-finding variant (Dürr and Høyer 1996). These run on fault-tolerant
  hardware and give at most a quadratic speed-up over checking every candidate.

**Sampling and amplitude estimation.** Bayesian chronological models are fitted by Markov chain Monte Carlo (Bronk
Ramsey 2009). Quantum amplitude estimation can at best quadratically reduce the number of samples needed for a given
precision (Montanaro 2015), and it needs fault tolerance.

**Quantum machine learning.** Quantum kernels and variational classifiers map each data point into a quantum state
and learn from overlaps between states (Havlíček et al. 2019; Schuld 2021). Their natural targets are provenance and
typological classification from composition, isotope or shape data. No general speed-up is known for classical data.
Small models can be simulated classically, and there is growing evidence against an advantage in practice (Slattery
et al. 2023; Thanasilp et al. 2024).

**Quantum simulation.** Computing the energy of a molecule or material with strongly correlated electrons is a
problem where quantum computers are expected to scale polynomially, while exact classical methods scale
combinatorially (Reiher et al. 2017; McArdle et al. 2020). Approaches:
- **NISQ:** the variational quantum eigensolver (VQE; Peruzzo et al. 2014) estimates energies on shallow circuits.
- **Fault-tolerant:** quantum phase estimation (QPE; Kitaev 1995) computes them to chosen precision.

Archaeological counterparts are found in archaeometry: corrosion of metals, pigment and glass chemistry, and dating
mechanisms. Industrial corrosion is already a declared target of quantum-chemistry work (Aguiar Hualde et al. 2024;
Elgammal and Maußner 2024; Jain and Di Felice 2025; Nguyen et al. 2026).

### 2.2 What "useful" means: five criteria

We call a quantum approach useful for an archaeological task if it could deliver an answer that is better or faster
than the best classical method, at a cost that some realistic machine could pay, and if that difference matters to
the archaeology. We rate each pairing of task and approach on five criteria (Table 1).

**Table 1.** Usefulness criteria and rating rules. F = favourable to quantum computing, N = neutral or mixed,
U = unfavourable.

| Criterion | Question | F if… | U if… |
|---|---|---|---|
| C1 Classical difficulty | Is the task hard for the best classical methods at archaeological sizes? | exact and approximate classical methods fail or are too slow at real sizes | exact or heuristic methods already solve real instances quickly |
| C2 Type of speed-up | What speed-up does the quantum approach offer over the best classical method? | super-quadratic, with theoretical support | heuristic, none, or slower than the best classical algorithm |
| C3 Resources | What machine and runtime would an advantage need? | feasible on near-term or modest fault-tolerant hardware in practical time | infeasible, or the advantage appears only at impractical runtimes |
| C4 Input and output cost | Is loading data and reading out the answer cheap? | small classical input, compact output | large datasets to encode, or very many repetitions to read out |
| C5 Archaeological payoff | Would a better answer change an interpretation or decision? | yes, directly | no, or only marginally |

N is used for intermediate cases. Ratings come from our own case studies where we have them, and otherwise from the
literature.

Verdicts follow a fixed rule:
1. A pairing can be useful only if C1 and C2 are both favourable. A quantum computer cannot help with a problem that
   is not hard, and cannot help with a hard problem without a real speed-up.
2. When both are favourable, C3 sets the horizon. N gives "conditionally useful, long-term"; U gives "long-term
   only".
3. All other pairings are "not useful". The wording depends on the evidence: "not useful" where we have our own case
   study, "not useful on current evidence" where the rating rests on published studies, and "unlikely to be useful"
   where it rests on theory alone.

C4 and C5 do not change the verdict, but they are reported because they show what an advantage would be worth.

C5 is the criterion that computer-science audits usually leave out. In archaeology it is often the deciding one. A
solver that optimises the wrong objective faster has no archaeological value.

## 3 Materials and methods

### 3.1 Rapid review

We ran a rapid review (single reviewer, AI-assisted screening) on 29 November 2026.

**Sources.** OpenAlex was searched through its API (title and abstract) and arXiv through its API. Four general web
searches served as a check.

**Search strands.** Five strands combined quantum-computing terms with archaeological and heritage terms:
- a core strand;
- optimisation;
- chronology;
- quantum machine learning;
- materials.

**Inclusion.** A study was included if it applied, simulated or specifically proposed a quantum-computing algorithm
for an archaeological, archaeometric or heritage problem. Excluded were:
- quantum sensing;
- quantum-inspired classical methods;
- QGIS;
- metaphorical uses of "quantum".

Quantum work on directly transferable problems with no heritage framing, such as industrial corrosion, was kept as
adjacent evidence.

**Screening.** Records were screened by title and then by abstract. The four studies that make quantitative claims
(D2–D4, D6) were then read in full and appraised for baselines, tuning and uncertainty.

**Simplifications.** We used one reviewer and two databases, with no citation chasing. One relevance-ranked set was
screened only to its top 200 of 241 records. The search strings, the record lists and the screening flow are in
Online Resource 1.

### 3.2 Case 1: seriation by quantum optimisation

**Datasets.** We used nine published datasets from North America, Europe and the Levant, ranging from 5 to 77 assemblages, graves or
levels. They are listed in Online Resource 2 and include:
- Nelson's (1916) stratified sherd counts from Pueblo San Cristobal;
- the Zuni ceramic assemblages (Peeples and Schachner 2012);
- the Münsingen-Rain graves (Hodson 1968; Kendall 1971).

Six datasets have an independent reference order: stratigraphic, dated or typological. Accuracy is the absolute
Kendall rank correlation |τ_b| between the recovered order and that reference.

**Objectives.** Dissimilarity between units was measured with the Brainerd–Robinson coefficient. We optimised three
seriation objectives:
- **path:** the shortest Hamiltonian path through the dissimilarity matrix;
- **linear:** Hubert's linear criterion;
- **inertia:** equivalent to the 2-SUM problem, which is NP-hard (George and Pothen 1997).

**Classical methods.** The classical baselines were:
- correspondence analysis (CA), the archaeological standard (Baxter 1994);
- spectral seriation;
- optimal leaf ordering;
- exact optima: the Held–Karp dynamic programme for path (Bellman 1962; Held and Karp 1962); a subset dynamic
  programme for linear, which we derived from a cut identity; and enumeration or large-neighbourhood search for
  inertia.

**Near-term quantum arm.** We formulated each objective as a quadratic unconstrained binary optimisation problem
(n² qubits, with penalty terms) and as a constraint-preserving XY-mixer QAOA (Hadfield et al. 2019). Both were run in
noiseless simulation, and selected circuits were also run on the noise model of a 156-qubit IBM Heron device (Fez).
A hybrid large-neighbourhood search, in which QAOA re-optimises windows of 6 units, extended the approach to the
large datasets.

A second comparison used 50 random subsets of the Zuni data at each of n = 8, 12, 16 and 20. On each subset, the
accuracy of every method was compared with that of CA by Wilcoxon signed-rank tests with Holm correction.

**Fault-tolerant quantum arm.** We costed Grover minimum-finding over the n!/2 distinct orderings:
- **Iterations:** (π/4)√(n!/2) iterations of a cost oracle.
- **Oracle cost:** Toffoli gates for the oracle were counted by hand from primitive arithmetic (Gidney 2018).
- **Machine assumptions:** a surface code with physical error rate 10⁻³ and a 1 % failure budget, with Toffoli times
  of 1, 10 and 100 µs.
- **Classical comparison:** the classical solvers' measured times were extrapolated to the same sizes for one core,
  10³ cores and 10⁶ cores.

Several choices favour the quantum side, so a "no advantage" result is robust:
- the optimal threshold is assumed known;
- magic-state factories and routing are ignored;
- the classical side uses simple solvers.

### 3.3 Case 2: bronze-disease chemistry by quantum simulation

"Bronze disease" is the cycle in which copper(I) chloride (nantokite, CuCl), in the presence of moisture and oxygen,
converts to powdery copper(II) hydroxychlorides that disrupt the object (Scott 2000, 2002). Its control by drying and
by inhibitors such as benzotriazole (Madsen 1967) is a central problem in conserving archaeological copper alloys.
The electronic structure of copper–chlorine species, with open copper 3d shells and charge-transfer states, is the
kind of correlated chemistry where quantum simulation is expected to help most.

**Models.** We studied two molecular models:
- CuCl, along its bond-stretching coordinate (1.85–4.5 Å);
- the [CuCl₄]²⁻ complex, standing in for copper(II) chloride species.

**Classical references.** Hartree–Fock, CCSD(T) and complete-active-space configuration interaction (CASCI and
CASSCF) were computed with PySCF (Sun et al. 2020).

**Near-term quantum arm.** Active-space Hamiltonians of 8 and 12 qubits were mapped with the Jordan–Wigner
transformation. The mapping was checked against CASCI to within 10⁻¹¹ Ha. VQE was run with a unitary-coupled-cluster
type ansatz of all single and double excitations, in noiseless simulation. The shots needed for chemical accuracy
(1.6 mHa) were then estimated from the 1-norm of the Hamiltonian.

**Fault-tolerant quantum arm.** We estimated QPE costs with double factorisation (von Burg et al. 2021; Lee et al.
2021) for active spaces of 20–60 orbitals. These were compared with the largest exact configuration-interaction
calculation reported, 9.1 × 10¹¹ determinants (Vogiatzis et al. 2017). The surface-code assumptions matched Case 1.

### 3.4 Case 3: classifying finds with a quantum kernel

**Tasks.** We used three tasks from the archdata R package (Carlson 2017):
- Romano-British pottery assigned to region from nine oxide concentrations (n = 48, 3 classes; Tubb et al. 1980);
- Romano-British glass assigned to furnace site from eleven elements (n = 105, 2 classes; Jackson 1992, via Baxter
  1994);
- Danish Funnel Beaker (TRB) vessels assigned to form from 16 shape landmarks (n = 118, 3 classes; Madsen 1988).

**Preprocessing.** Compositions were log-transformed. All data were standardised and reduced by principal components
to 4 or 8 dimensions. Every step was fitted on training folds only.

**Quantum model.** The quantum model was a support vector machine on a fidelity kernel. A ZZ feature map (Havlíček et
al. 2019) with a bandwidth parameter (Shaydulin and Wild 2022) encoded each find, using one qubit per component.

**Classical models.** The quantum model was compared with linear discriminant analysis (LDA), logistic regression,
k-nearest neighbours, random forest, an RBF-kernel support vector machine and a majority-class baseline.

**Evaluation.** All models were tuned with the same nested procedure: 5-fold cross-validation repeated 10 times
(50 test folds), with an inner 3-fold search. The score was balanced accuracy. Paired differences were tested with the
corrected resampled t-test (Nadeau and Bengio 2003).

**Additional checks.**
- A finite-shot version (1,024 shots per kernel entry) measured the effect of sampling noise.
- A sensitivity run extended the bandwidth grid downwards.
- The number of circuits and shots per fit gave the hardware cost.

### 3.5 Reproducibility

All code, data and results are in Online Resources 2–6. These comprise four executable notebooks, one per case and one
for the matrix, together with the result tables. The archaeological datasets are published, and the simulations use
open-source software (Qiskit, PennyLane, PySCF and scikit-learn).

## 4 Results

### 4.1 The published record

Of about 420 records retrieved, 24 were screened at abstract level. Eight studies applied or proposed a quantum
algorithm for a heritage problem (Table 2), three were context papers, and six were adjacent industrial or
geochemical studies.

**Table 2.** Published applications of quantum algorithms to archaeological and heritage problems (to November
2026).

| Study | Task | Quantum method | Platform | Classical comparison |
|---|---|---|---|---|
| Guingo et al. 2026 | Artefact image classification | Quantum neural network | Not retrievable | Not retrievable (paywalled) |
| Kayıkcı et al. 2026 | Vessel class of 949 sherds from 2 measurements | Quantum SVM, 2 qubits | Simulator, 1,024 shots | Decision tree 72.6 % vs quantum 52.1 % (majority class 48.9 %) |
| Alviz-Meza et al. 2026 | Lead-isotope provenance clustering | Fidelity kernel, 3 qubits | Simulator | Quantum best at one cluster number only; classical solution matches known provinces better |
| Fan et al. 2026 | Heritage image and caption recognition | Hybrid quantum–classical network | Simulator | +0.7–1.0 % F1, single test split, no variance |
| Chiatto et al. 2025 | Visitor routing at a site | QAOA | Simulator, simplified | No quantitative comparison |
| Wang and Ha 2026 | Heritage tourism matching | QAOA with quantum walk | Simulator | Beats simulated annealing, tabu search and a genetic algorithm; exact MILP beats it (1.7–2.2 % gap) |
| Yu and Wang 2023 | Relic material simulation | Unspecified | Conceptual | None |
| Isea 2026 | Aramaic polysemy | Variational quantum NLP, 10 qubits | Not stated | None |

Four features stand out.

**The field is very young.** Seven of the eight studies date from 2025–2026. Every reported implementation ran on a
classical simulator with 2–10 qubits.

**Two strands are empty.** No study applies quantum optimisation to seriation or any other chronological inference,
and none applies quantum sampling to Bayesian chronology. Quantum optimisation in heritage has been used only for
visitor logistics.

**Where a classical comparison is reported in enough detail, classical methods match or win.**
- In Kayıkcı et al. (2026), the quantum classifier is barely above the majority-class rate, while a decision tree is
  20 points better.
- In Alviz-Meza et al. (2026), the quantum kernel is better on one clustering index at one cluster number, but the
  classical solution better matches the known isotopic provinces. The authors themselves disclaim any hardware
  speed-up.

**The two claims of quantum superiority lack controls.**
- Fan et al. (2026) report a gain of under one F1 point, on datasets the authors built, scored on the split used for
  tuning, with no variance.
- Wang and Ha (2026) beat other heuristics, but their own exact solver beats the quantum hybrid on the instances where
  it was run.

The published record therefore cannot settle the question. The next sections test each family directly.

### 4.2 Case 1: seriation

**Classical methods are fast and, at archaeological sizes, effectively sufficient.**
- Exact or best-known optima for all three objectives were reached in at most 2 s on every dataset (n = 5–77).
- The exact dynamic programmes certify optimality up to n ≈ 21–23 in seconds to minutes.
- Large-neighbourhood search reached the best-known inertia values in under 1 s.
- Correspondence analysis took under 0.1 s.

**A better optimum did not mean a better chronology.**
- On the Zuni data (n = 57), CA recovered the reference order with |τ_b| = 0.95. The inertia and linear optima
  scored 0.85 and 0.84, and the exact path optimum 0.22.
- In the subset experiment, the exact optima tied CA at n = 8 (Holm-corrected p = 0.22 for inertia). They were
  significantly worse at n = 12, 16 and 20 (p < 10⁻⁴ for every objective). None of the nine methods tested beat CA.
- On Nelson's stratified levels (n = 10), the path optimum (0.91) did better than CA (0.73).

The choice of objective therefore matters more than the quality of the solver, and no single objective is best
everywhere.

**Near-term quantum optimisation fails early.**
- XY-mixer QAOA concentrated probability on good orderings: on Merzbach (n = 8, inertia), the optimum was 1,747 times
  more likely than under random sampling.
- But reaching the optimum with 99 % confidence at n = 10 (Nelson) needed 12,180–29,693 shots, depending on the
  objective. Classical solvers need milliseconds.
- On the IBM Fez noise model, the n = 4 circuits (16 qubits, about 2,300 two-qubit gates) returned no valid orderings
  at all.
- The hybrid neighbourhood search did reach CA-level accuracy on Zuni (|τ_b| = 0.86). But it took about 60 s, where
  the classical version of the same search took 0.12 s.

**Fault-tolerant Grover search is never practical** (Fig. 1a).
- For the path and linear objectives, √(n!) grows faster than the 2ⁿ of dynamic programming from n = 9 onward. Even
  at its best size, quantum search is at least 3,600 times slower than the classical programme.
- For the inertia objective, where no subset programme is known, Grover search beats single-core enumeration only at
  n = 16 (1 µs Toffolis), 18 (10 µs) or 19 (100 µs). At those sizes, both machines need between days and decades.
  The quantum side would need about 185–254 logical qubits and roughly 0.4–0.6 million physical qubits.
- Giving the classical side 10³ cores moves the crossover to n = 21–24, where the quantum run would take 20 to
  300,000 years.
- These inertia crossovers are measured against full enumeration, the weakest exact classical method. A
  branch-and-bound solver would push them to larger n.

Because the crossover is set by n! against √(n!), even a tenfold error in our gate counts shifts it by only one or
two units.

### 4.3 Case 2: bronze-disease chemistry

**The physics that matters needs large active spaces.**
- The correlation energy of the valence electrons, recovered by CCSD(T) in under a second, was 410–461 mHa across the
  CuCl bond coordinate.
- The small active spaces a near-term device could treat (8–12 qubits) captured only 0.04–23 mHa of it.
- Single-reference methods begin to struggle at the stretched bond: the (T) correction grows from 14 mHa at
  equilibrium to 51 mHa at 4.5 Å. This is the regime where quantum methods are usually motivated.

**VQE adds nothing today.**
- In 8- and 12-qubit spaces, VQE reproduced the exact active-space energy to within 0.052 mHa.
- Exact CASCI gave the same numbers in 0.01–0.16 s.
- On hardware, each energy would need roughly 5–36 million shots. The circuits have 268–1,422 two-qubit gates, far
  beyond current error rates.

**Fault-tolerant QPE reaches beyond exact classical methods** (Fig. 1b).
- For active spaces of 30–60 orbitals (CuCl) and 25–50 orbitals ([CuCl₄]²⁻), double-factorised QPE needs 1,417–5,090
  logical qubits and 1.5 × 10⁹ to 3.8 × 10¹⁰ Toffoli gates.
- At 10 µs per Toffoli, that is 4.1 hours to 4.4 days per energy, on roughly 2–11 million physical qubits.
- The determinant counts of these spaces (10¹²–10²⁷) exceed the largest exact calculation reported (9.1 × 10¹¹).
- The quantum cost grows polynomially with the active space, while exact classical cost grows combinatorially.

This is the only one of our three cases with a credible asymptotic advantage. It is an advantage over exact methods,
however. Approximate classical methods such as CCSD(T), DMRG and selected configuration interaction remain strong
competitors, and Lee et al. (2023) find no evidence yet of a generic exponential advantage in ground-state chemistry.

### 4.4 Case 3: classifying finds

**No advantage on any task** (Fig. 1c).

**Accuracy.** Balanced accuracy for the quantum kernel was 0.950 for pottery, 0.876 for glass and 0.724 for TRB
form. The best classical models scored 0.964 (LDA, RBF-SVM and k-NN), 0.896 (LDA) and 0.870 (logistic regression).

**Tests against the RBF-SVM.**
- The quantum kernel was not significantly different on pottery (−0.014, p = 0.55) or glass (−0.016, p = 0.63).
- It was significantly worse on TRB form (−0.117, p = 0.048).
- It was also significantly worse than logistic regression on TRB form (−0.146, p = 0.008).

**Bandwidth.**
- With the pre-specified grid, the quantum kernel chose the smallest bandwidth on offer in 146 of 150 folds, sitting
  on the edge of its search space.
- With the grid extended downwards, its TRB score rose to 0.857, no longer different from the RBF-SVM (+0.016,
  p = 0.75). The other tasks barely moved.
- The extended grid gave the quantum model more tuning than any classical model received. "Matching classical
  models" is therefore a generous reading.

**Concentration.** At larger bandwidths the kernel concentrated: the mean off-diagonal value was below 0.01, so all
pairs of finds looked almost equally dissimilar (Thanasilp et al. 2024).

**Shot noise.** With finite shots (1,024 per entry), the TRB score fell further, to 0.673.

**Cost.**
- A single model fit would need 1,083–6,627 kernel circuits, or about 1–7 million shots. Including hyperparameter
  tuning, that rises to 27–160 million.
- The RBF-SVM fits and predicts in under 1 ms.
- The 4–8 qubit circuits used here can be simulated exactly on a laptop, so running them on hardware cannot give a
  speed-up.

These results agree with published numerical evidence against advantage for fidelity kernels on classical data
(Slattery et al. 2023). They neither reproduce the small gain reported by Fan et al. (2026) nor fall as far behind as
the model of Kayıkcı et al. (2026). Most of the published differences probably reflect how the models were
evaluated, not the method itself.

**Figure 1.** Evidence from the three case studies:
- **(a)** Case 1: time to the exact seriation optimum, for fault-tolerant Grover search at 1, 10 and 100 µs per
  Toffoli and for exact classical solvers, against the number of units n. The nine datasets are marked.
- **(b)** Case 2: exact classical configuration-interaction cost against QPE runtime as the active space grows, with
  the largest exact calculation reported.
- **(c)** Case 3: balanced accuracy of classical and quantum-kernel classifiers on three archaeological tasks
  (mean ± s.d. over 50 test folds).

## 5 Discussion

### 5.1 The usefulness matrix

Figure 2 combines the review and the case studies into ratings for ten pairings of task and approach. The full
reasons for each rating are in Online Resource 5.

**Two pairings survive, both in fault-tolerant chemistry:**
- small-molecule and cluster models of corrosion or pigment chemistry with QPE are **conditionally useful in the long
  term**: C1 and C2 favourable, C3 neutral;
- periodic surface and solid models are **long-term only**, because published estimates put them at 2,292–38,598
  logical qubits and 10¹³–10¹⁶ T gates (Nguyen et al. 2026).

**The other eight are not useful, or unlikely to be:**
- QAOA and Grover search for seriation (two objective classes);
- quantum optimisation for routing and logistics;
- quantum Monte Carlo for Bayesian chronology;
- quantum kernels for composition and shape data;
- hybrid quantum neural networks for images;
- VQE for small active spaces.

**Every near-term pairing is unfavourable on C1, C2 and C3 together.** For each of them, a classical method already
gives the same or a better answer in milliseconds.

**C5, archaeological payoff, is never rated favourable.**
- For seriation, the chronology depends more on the choice of objective than on solving it exactly.
- For classification, the quantum model reaches the same groupings.
- For chemistry, the benefit to conservation is real but indirect.

**Robustness of the verdicts.** The ratings are our own, so we asked how many one-level changes (U to N, or N to F)
would move each verdict:
- No "not useful" verdict changes with a single changed rating.
- Inertia seriation with Grover search would need two changes: C1 and C2 both raised to F.
- Bayesian chronology would need three.
- The remaining six negative pairings would each need four.
- The two positive verdicts are the fragile ones: lowering C1 or C2 by one level for chemistry removes them. This is
  the uncertainty Lee et al. (2023) raise about approximate classical methods.

The negative verdicts are therefore robust to disagreement about individual ratings, while the positive verdicts are
not.

The ten pairings cover every combination of task and approach found in the review, together with those our case
studies test.

**Figure 2.** Usefulness matrix. Ten pairings of an archaeological task with a quantum approach, rated favourable
(F), neutral (N) or unfavourable (U) on criteria C1–C5, with the verdict reached by the rule in Section 2.2 and the
source of evidence.

### 5.2 Why the type of speed-up decides

The matrix separates the families by C2, the type of speed-up, more than by any other criterion. The reason is
general and does not depend on today's hardware.

**Quadratic speed-ups do not survive error correction at archaeological sizes.**
- A logical operation on a fault-tolerant machine is expected to be about 10³–10⁵ times slower than a classical one.
  A quadratic speed-up must first overcome that constant factor, which needs very large problems and very long runs
  (Babbush et al. 2021).
- Case 1 shows this in a specific case. Where a good classical algorithm exists (dynamic programming for path and
  linear seriation), Grover search has no advantage at all. Where one does not (inertia), the crossover falls at
  sizes where both computations take years, and where heuristics already solve the problem in a fraction of a
  second.
- The same argument applies to quantum Monte Carlo for chronological models. Desktop software already fits these
  models routinely, and their precision is rarely limited by the number of samples.

**Heuristic speed-ups offer no guarantee.**
- QAOA, VQE and quantum kernels have no proven advantage. Their small instances can be simulated classically, and
  growing them on noisy hardware makes them less reliable (Case 1, the Fez noise model).
- Quantum annealers, which we did not test, are also heuristic. The same argument therefore applies to them: at
  archaeological sizes they compete with classical solvers that already finish in seconds.

**Quantum machine learning also has input and output costs.**
- Encoding a classical dataset into quantum states, then estimating every pairwise kernel value, costs time that
  grows with the square of the sample count (Aaronson 2015).
- Some apparent quantum gains vanish once classical algorithms are given the same access to the data (Tang 2019;
  Huang et al. 2021).
- Kernel concentration forces small bandwidths, which make the quantum kernel behave increasingly like a classical
  one (Shaydulin and Wild 2022; Thanasilp et al. 2024).

**Only simulation of correlated electrons has a super-quadratic separation from exact classical methods, with small
input and compact output.** That is why it is the only family to survive. It does so on a narrow front: the
comparison that matters is with the best approximate classical method, not the exact one (Lee et al. 2023).

### 5.3 Archaeological payoff and practical guidance

The criteria most specific to archaeology are C1 and C5.

C1 asks whether archaeological instances are actually hard. Archaeological datasets are often small: tens of
assemblages, hundreds of samples, a handful of features. At these sizes, classical methods that are exponential in
theory are fast in practice.

C5 asks whether a better answer would matter. For seriation, the main limits on a chronology are the data and the
model:
- whether types follow unimodal popularity curves;
- how dissimilarity is measured;
- which objective is chosen.

Solving the objective more exactly does not address any of these limits.

For conservation chemistry, accurate energies could in principle help with two concrete questions:
- the relative stability of nantokite and the copper(II) hydroxychlorides at the humidity levels found in museums,
  which bears on safe storage conditions;
- how strongly inhibitors such as benzotriazole bind to copper(I) chloride surfaces.

Both questions concern surfaces and solids in contact with water, and these are the most expensive systems to model
(Nguyen et al. 2026). Both are also answered today by experiment: humidity-controlled storage trials and electrochemical
testing of inhibitors (Scott 2002). A better molecular energy would therefore inform an understanding of mechanisms,
not change what a conservator does.

We condense this into a five-question flowchart (Fig. 3):
1. Do classical methods already give good enough answers at your problem size?
2. Would a better answer change the interpretation or a conservation decision?
3. Is there a known better-than-quadratic quantum speed-up for this class of problem?
4. Is the input small and classical, rather than a large dataset?
5. Does it need fault tolerance?

A problem passes only if the answers to questions 1–4 are no, yes, yes and yes. For such a problem, the honest next
step is a resource estimate compared with the best approximate classical method, not a pilot on today's hardware.

**Figure 3.** Decision flowchart: "Should I use a quantum computer for this archaeological problem?"

For readers and reviewers of new studies, we propose a ten-item checklist (Box 1). It is drawn from the controls that
were repeatedly missing in the studies we appraised.

> **Box 1. Checklist for a claimed quantum advantage in archaeology**
> 1. A majority-class or chance baseline.
> 2. Strong classical baselines tuned with the same budget as the quantum model.
> 3. For optimisation, the exact or best-known classical optimum.
> 4. Classical replacements of matching size for any quantum layer.
> 5. Repeated cross-validation or several seeds, with uncertainty and a significance test.
> 6. No tuning on the test set.
> 7. Finite shots and noise, or at least a stated shot budget.
> 8. Hardware or noise-model runs, or a resource estimate for scale.
> 9. A statement of whether the quantum part can be simulated classically.
> 10. Public code and data.

### 5.4 What would change the verdicts, and limitations

**Sensitivity.** The verdicts are robust to plausible hardware progress.
- Faster logical gates or lower error rates shift the Case 1 crossover by only a few units and leave the Case 3 cost
  quadratic in sample size.
- What could change the picture is a new quantum algorithm with a super-quadratic speed-up for an archaeological
  problem class, or archaeological problems much larger than today's.
- In chemistry, stronger classical approximations would weaken the conditional case, while cheaper error correction
  would strengthen it.

**Limitations.**
- The review had a single reviewer, used two databases, and read only four full texts. One study (Guingo et al.
  2026) could be assessed from its metadata only.
- The fault-tolerant gate counts in Case 1 are hand counts, not compiled circuits. We estimate they could be off by a
  factor of 2–10, which moves the crossover by 1–2 units.
- VQE in Case 2 was noiseless. The molecular models stand in for what are, in reality, surfaces and solids in water.
- Case 3 used three small datasets.
- Three families (routing, chronology and images) were rated from the literature alone. Those verdicts are worded
  more cautiously.

**Out of scope.** We also left aside two other ways in which quantum technology already touches heritage:
- quantum sensing (magnetometry and gravimetry), which may become useful for field survey sooner than any algorithm;
- the threat to cryptography used in digital archives, which calls for migration to post-quantum methods
  (Trček 2025).

Both deserve separate treatment.

## 6 Conclusion

Quantum algorithms are not useful for archaeology's computational problems today, and for most of those problems
there is no foreseeable route to usefulness. The decisive factors are not machine size but the type of speed-up on
offer and whether a better answer would change an archaeological conclusion.

**Seriation and classification fail on both counts.** Classical methods solve real instances in milliseconds. The
best quantum speed-ups are heuristic or quadratic, and a better optimum or a different kernel does not yield a better
chronology or classification.

**One credible long-term case remains: fault-tolerant simulation of correlated corrosion and pigment chemistry.** It
needs thousands of logical qubits and hours to days per energy, and it must still beat the best approximate classical
methods. Its value to archaeology would be indirect, through a better understanding of mechanisms.

For archaeologists, the practical advice is:
- keep using classical methods;
- treat claims of quantum advantage with the checklist in Box 1;
- reserve quantum effort for problems that pass all five questions of the decision flowchart.

---

## Declarations

**Funding.** This research did not receive any specific grant from funding agencies in the public, commercial or
not-for-profit sectors.

**Competing interests.** The author has no competing interests to declare.

**Data and code availability.** All code, notebooks and result tables are provided as Online Resources 1–6 and are
deposited on Zenodo (https://doi.org/10.5281/zenodo.[TO BE ADDED BY AUTHOR]). The archaeological datasets are previously published (see
Section 3).

**Author contributions.** Q.C.N. designed the study, carried out the analyses and wrote the manuscript.

**Use of AI tools.** An AI assistant (Claude, Anthropic) was used for literature screening, code development and
drafting of the text. The author checked all analyses, results and references and takes full responsibility for the
content.

---

## References

*Checked against Crossref or DataCite on 2026-12-02 (Bickler, Huggett and Marwick added after review). Entries marked ‡ are books, chapters or theses that are not in
Crossref; check them against a library catalogue.*

- Aaronson S (2015) Read the fine print. Nat Phys 11(4):291–293. https://doi.org/10.1038/nphys3272
- Aguiar Hualde JM, Kowalik M, Remme L, Wolff FE, van Velzen J, Killick W, Böttcher R, Weimer C, Krauser J, Marsili E (2024) Quantum computing in corrosion modeling: bridging research and industry. arXiv:2412.07933. https://doi.org/10.48550/arXiv.2412.07933
- Alviz-Meza A, Valencia-Arias A, Díaz F, Rojas-Flores S (2026) Quantum-kernel benchmark for isotopic provenance clustering in the Andes region. Quantum Rep 8(3):58. https://doi.org/10.3390/quantum8030058
- Babbush R, McClean JR, Newman M, Gidney C, Boixo S, Neven H (2021) Focus beyond quadratic speedups for error-corrected quantum advantage. PRX Quantum 2(1):010103. https://doi.org/10.1103/PRXQuantum.2.010103
- Baxter MJ (1994) Exploratory multivariate analysis in archaeology. Edinburgh University Press, Edinburgh ‡
- Bellman R (1962) Dynamic programming treatment of the travelling salesman problem. J ACM 9(1):61–63. https://doi.org/10.1145/321105.321111
- Bickler SH (2021) Machine learning arrives in archaeology. Adv Archaeol Pract 9(2):186–191. https://doi.org/10.1017/aap.2021.6
- Bronk Ramsey C (2009) Bayesian analysis of radiocarbon dates. Radiocarbon 51(1):337–360. https://doi.org/10.1017/S0033822200033865
- Carlson DL (2017) Quantitative methods in archaeology using R. Cambridge University Press, Cambridge ‡
- Chiatto A, Colace F, Massa A, Trezza G, Troiano A, Valentino C, Lasala Zullo NC (2025) From classical to quantum optimization: enhancing cultural heritage visits through adaptive path planning. In: 2025 IEEE International Conference on Quantum Artificial Intelligence (QAI), pp 247–252. https://doi.org/10.1109/qai63978.2025.00046
- Dürr C, Høyer P (1996) A quantum algorithm for finding the minimum. arXiv:quant-ph/9607014. https://doi.org/10.48550/arXiv.quant-ph/9607014
- Elgammal K, Maußner M (2024) A quantum computing approach to simulating corrosion inhibition. arXiv:2412.00951. https://doi.org/10.48550/arXiv.2412.00951
- Fan T, Wang H, Zhao Y, Zhou S (2026) Multimodal cultural heritage image recognition based on quantum and classical multimodal fusion network. npj Herit Sci 14(1):160. https://doi.org/10.1038/s40494-026-02419-5
- Farhi E, Goldstone J, Gutmann S (2014) A quantum approximate optimization algorithm. arXiv:1411.4028. https://doi.org/10.48550/arXiv.1411.4028
- George A, Pothen A (1997) An analysis of spectral envelope reduction via quadratic assignment problems. SIAM J Matrix Anal Appl 18(3):706–732. https://doi.org/10.1137/S089547989427470X
- Gidney C (2018) Halving the cost of quantum addition. Quantum 2:74. https://doi.org/10.22331/q-2018-06-18-74
- Grover LK (1996) A fast quantum mechanical algorithm for database search. In: Proceedings of the 28th Annual ACM Symposium on Theory of Computing (STOC '96), pp 212–219. https://doi.org/10.1145/237814.237866
- Guingo BC, de Souza LC, Krempser da Silva E, Cisneiros D, Portugal R (2026) Image classification of archaeological artifacts using quantum neural networks. Digit Appl Archaeol Cult Herit 41:e00539. https://doi.org/10.1016/j.daach.2026.e00539
- Hadfield S, Wang Z, O'Gorman B, Rieffel EG, Venturelli D, Biswas R (2019) From the quantum approximate optimization algorithm to a quantum alternating operator ansatz. Algorithms 12(2):34. https://doi.org/10.3390/a12020034
- Havlíček V, Córcoles AD, Temme K, Harrow AW, Kandala A, Chow JM, Gambetta JM (2019) Supervised learning with quantum-enhanced feature spaces. Nature 567(7747):209–212. https://doi.org/10.1038/s41586-019-0980-2
- Held M, Karp RM (1962) A dynamic programming approach to sequencing problems. J Soc Ind Appl Math 10(1):196–210. https://doi.org/10.1137/0110015
- Hodson FR (1968) The La Tène cemetery at Münsingen-Rain: catalogue and relative chronology. Acta Bernensia 5. Stämpfli, Bern ‡
- Hoefler T, Häner T, Troyer M (2023) Disentangling hype from practicality: on realistically achieving quantum advantage. Commun ACM 66(5):82–87. https://doi.org/10.1145/3571725
- Huang H-Y, Broughton M, Mohseni M, Babbush R, Boixo S, Neven H, McClean JR (2021) Power of data in quantum machine learning. Nat Commun 12(1):2631. https://doi.org/10.1038/s41467-021-22539-9
- Huggett J (2015) A manifesto for an introspective digital archaeology. Open Archaeol 1(1). https://doi.org/10.1515/opar-2015-0002
- Isea R (2026) Using quantum machine learning to resolve ambiguity in Aramaic. Eur J Appl Sci Eng Technol 4(2):17–24. https://doi.org/10.59324/ejaset.2026.4(2).02
- Jackson CM (1992) A compositional analysis of Roman and early post-Roman glass and glass working waste from selected British sites. PhD thesis, University of Bradford ‡
- Jain N, Di Felice R (2025) A quantum computational method for corrosion inhibition. J Chem Theory Comput 21(11):5697–5711. https://doi.org/10.1021/acs.jctc.5c00469
- Kayıkcı D, Çokay Kepçe S, Özden Gerçeker S, Barceló JA (2026) Statistical analysis and machine learning based functional classification of SRSW pottery from Perge: a comparison of classical and quantum machine learning approaches. SSRN preprint. https://doi.org/10.2139/ssrn.6329483
- Kendall DG (1971) Seriation from abundance matrices. In: Hodson FR, Kendall DG, Tăutu P (eds) Mathematics in the archaeological and historical sciences. Edinburgh University Press, Edinburgh, pp 215–252 ‡
- Kitaev AY (1995) Quantum measurements and the Abelian stabilizer problem. arXiv:quant-ph/9511026. https://doi.org/10.48550/arXiv.quant-ph/9511026
- Lee J, Berry DW, Gidney C, Huggins WJ, McClean JR, Wiebe N, Babbush R (2021) Even more efficient quantum computations of chemistry through tensor hypercontraction. PRX Quantum 2(3):030305. https://doi.org/10.1103/PRXQuantum.2.030305
- Lee S, Lee J, Zhai H, Tong Y, Dalzell AM, Kumar A, Helms P, Gray J, et al. (2023) Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry. Nat Commun 14(1):1952. https://doi.org/10.1038/s41467-023-37587-6
- Madsen HB (1967) A preliminary note on the use of benzotriazole for stabilizing bronze objects. Stud Conserv 12(4):163–167. https://doi.org/10.2307/1505414
- Madsen T (1988) Multivariate statistics and archaeology. In: Madsen T (ed) Multivariate archaeology: numerical approaches in Scandinavian archaeology. Aarhus University Press, Aarhus, pp 7–28 ‡
- Marwick B (2017) Computational reproducibility in archaeological research: basic principles and a case study of their implementation. J Archaeol Method Theory 24(2):424–450. https://doi.org/10.1007/s10816-015-9272-9
- McArdle S, Endo S, Aspuru-Guzik A, Benjamin SC, Yuan X (2020) Quantum computational chemistry. Rev Mod Phys 92(1):015003. https://doi.org/10.1103/RevModPhys.92.015003
- Montanaro A (2015) Quantum speedup of Monte Carlo methods. Proc R Soc A 471(2181):20150301. https://doi.org/10.1098/rspa.2015.0301
- Nadeau C, Bengio Y (2003) Inference for the generalization error. Mach Learn 52(3):239–281. https://doi.org/10.1023/A:1024068626366
- Nelson NC (1916) Chronology of the Tano ruins, New Mexico. Am Anthropol 18(2):159–180. https://doi.org/10.1525/aa.1916.18.2.02a00010
- Nguyen N, Watts TW, Link B, Williams KS, Sanders YR, Elman SJ, Kieferova M, Bremner MJ, et al. (2026) Quantum computing for corrosion simulation: workflow and resource analysis. npj Quantum Inf 12(1):27. https://doi.org/10.1038/s41534-025-01171-1
- O'Brien MJ, Lyman RL (1999) Seriation, stratigraphy, and index fossils: the backbone of archaeological dating. Kluwer Academic/Plenum, New York. https://doi.org/10.1007/b110115
- Peeples MA, Schachner G (2012) Refining correspondence analysis-based ceramic seriation of regional data sets. J Archaeol Sci 39(8):2818–2827. https://doi.org/10.1016/j.jas.2012.04.040
- Peruzzo A, McClean J, Shadbolt P, Yung M-H, Zhou X-Q, Love PJ, Aspuru-Guzik A, O'Brien JL (2014) A variational eigenvalue solver on a photonic quantum processor. Nat Commun 5:4213. https://doi.org/10.1038/ncomms5213
- Petrie WMF (1899) Sequences in prehistoric remains. J Anthropol Inst G B Irel 29(3/4):295–301. https://doi.org/10.2307/2843012
- Preskill J (2018) Quantum computing in the NISQ era and beyond. Quantum 2:79. https://doi.org/10.22331/q-2018-08-06-79
- Reiher M, Wiebe N, Svore KM, Wecker D, Troyer M (2017) Elucidating reaction mechanisms on quantum computers. Proc Natl Acad Sci USA 114(29):7555–7560. https://doi.org/10.1073/pnas.1619152114
- Robinson WS (1951) A method for chronologically ordering archaeological deposits. Am Antiq 16(4):293–301. https://doi.org/10.2307/276978
- Schuld M (2021) Supervised quantum machine learning models are kernel methods. arXiv:2101.11020. https://doi.org/10.48550/arXiv.2101.11020
- Scott DA (2000) A review of copper chlorides and related salts in bronze corrosion and as painting pigments. Stud Conserv 45(1):39–53. https://doi.org/10.1179/sic.2000.45.1.39
- Scott DA (2002) Copper and bronze in art: corrosion, colorants, conservation. Getty Conservation Institute, Los Angeles ‡
- Shaydulin R, Wild SM (2022) Importance of kernel bandwidth in quantum machine learning. Phys Rev A 106(4):042407. https://doi.org/10.1103/PhysRevA.106.042407
- Slattery L, Shaydulin R, Chakrabarti S, Pistoia M, Khairy S, Wild SM (2023) Numerical evidence against advantage with quantum fidelity kernels on classical data. Phys Rev A 107(6):062417. https://doi.org/10.1103/PhysRevA.107.062417
- Sun Q, Zhang X, Banerjee S, Bao P, Barbry M, Blunt NS, et al. (2020) Recent developments in the PySCF program package. J Chem Phys 153:024109. https://doi.org/10.1063/5.0006074
- Tang E (2019) A quantum-inspired classical algorithm for recommendation systems. In: Proceedings of the 51st Annual ACM SIGACT Symposium on Theory of Computing (STOC 2019), pp 217–228. https://doi.org/10.1145/3313276.3316310
- Thanasilp S, Wang S, Cerezo M, Holmes Z (2024) Exponential concentration in quantum kernel methods. Nat Commun 15(1):5200. https://doi.org/10.1038/s41467-024-49287-w
- Trček D (2025) Heritage preservation in quantum computing era – reference procedures. npj Herit Sci 13(1):210. https://doi.org/10.1038/s40494-025-01782-z
- Tubb A, Parker AJ, Nickless G (1980) The analysis of Romano-British pottery by atomic absorption spectrophotometry. Archaeometry 22(2):153–171. https://doi.org/10.1111/j.1475-4754.1980.tb00939.x
- Vogiatzis KD, Ma D, Olsen J, Gagliardi L, de Jong WA (2017) Pushing configuration-interaction to the limit: towards massively parallel MCSCF calculations. J Chem Phys 147(18):184111. https://doi.org/10.1063/1.4989858
- von Burg V, Low GH, Häner T, Steiger DS, Reiher M, Roetteler M, Troyer M (2021) Quantum computing enhanced computational catalysis. Phys Rev Res 3(3):033055. https://doi.org/10.1103/PhysRevResearch.3.033055
- Wang J, Ha J (2026) Simulation-based hybrid quantum–classical QAOA–QWS heuristic for tourist–scenic spot–ICH ternary matching in rural cultural tourism. Discov Comput 29(1):837. https://doi.org/10.1007/s10791-026-10791-w
- Yu L, Wang H (2023) Research on digitization of cultural relics based on nondestructive testing and quantum computer. Front Artif Intell Appl. https://doi.org/10.3233/faia230926

## Online Resources (Electronic Supplementary Material)

1. Rapid-review protocol, search strings, record lists and full-text appraisal.
2. Case 1 notebook: datasets, objectives, classical and quantum results, resource estimate.
3. Case 2 notebook: chemistry models, classical references, VQE, QPE estimates.
4. Case 3 notebook: datasets, protocol, results, tests, cost.
5. Usefulness-matrix notebook: criteria, verdict rule, all ten pairings with reasons.
6. Result tables (CSV).
