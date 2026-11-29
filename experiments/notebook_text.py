"""Interpretation paragraphs for quantum_seriation_benchmark.ipynb.

Every number quoted here was read from results/*.csv produced by experiments e1-e5 (seed 2026).
If you rerun the experiments with other settings, re-check these paragraphs.
"""

TEXT = dict(
    data=r"""
**Nine published datasets from four continents.** Six have an independent ground truth: stratigraphy
(Nelson, Compiègne), dated building phases (Merzbach, Boves), mean ceramic dates anchored by tree-ring-dated
wares (Zuni), and the typological sub-periods of Bornholm. The Bornholm truth was derived partly from the same
artefacts, so it is circular and we report it but do not lean on it. The other three (Münsingen-Rain, Mississippi, Tell
el-Far'ah South) have no truth and serve as application cases. Sizes run from 5 to 77 assemblages, and the data types
cover count tables and presence/absence (incidence) matrices.
""",

    e1=r"""
**The objective matters more than the solver.**

- **Small stratified sets.** The exact minimum-path (Hamiltonian-path) optimum is the best method here. On Nelson it
  scores |τ_b| = 0.911 against 0.733 for correspondence analysis (CA). Compiègne and Merzbach are recovered
  perfectly by almost every method.
- **Large sets.** The path optimum breaks down: Zuni scores 0.220 and Bornholm 0.678. CA gives 0.949 and 0.812 on
  the same sets. The reason is that a path only rewards *adjacent* similarity, so many orderings that are globally wrong
  are near-ties.
- **Global objectives.** The linear and inertia objectives penalise dissimilar assemblages in proportion to (or the
  square of) their distance in the sequence. They stay robust at every size (Zuni 0.837 and 0.847, Bornholm 0.801 and
  0.802) and keep most of the path optimum's gain on Nelson (0.867).
- **Hybrid quantum–classical search.** Q-LNS with XY-QAOA windows reaches the best inertia value known on every dataset.
  Its largest gap is 0.06 % on Münsingen.
- **Annealing the full QUBO.** Simulated annealing on the full one-hot QUBO lands 1–12 % above that value.
""",

    bootstrap=r"""
**Resampling confirms the pattern.** For each dataset we resampled 100 times: multinomial resampling of the sherd
counts, or resampling of the artefact types for incidence data.

- **Path optimum on large sets.** It is unstable. Its 95 % intervals on Zuni and Bornholm span roughly 0.17–0.77.
- **CA and inertia.** Both stay tight, with means of 0.81 and 0.80 on Bornholm and 0.91 and 0.82 on Zuni.
- **Nelson.** The ranking flips. Path and OLO (≈ 0.89) beat inertia (0.83), and inertia beats CA (0.75).

So no single method dominates. A reviewer-proof claim is about *objectives*: local (path) objectives suit short
sequences with sharp transitions, and global objectives suit long, noisy ones.
""",

    e2=r"""
**200 Zuni sub-problems (50 each at n = 8, 12, 16 and 20), scored against mean ceramic dates.**

- **CA is the most accurate method, and significantly so for n ≥ 12.** The Friedman test gives p < 10⁻⁴⁰ at
  each of n = 12, 16 and 20. CA's mean |τ_b| rises from 0.87 to 0.93 with n. The inertia optimum stays at
  0.82–0.85, a median deficit of 0.07–0.08 (Holm-corrected Wilcoxon p < 10⁻⁴, rank-biserial r ≈ −0.8).
- **At n = 8, no criterion optimum differs significantly from CA** (Holm p = 0.22).
- **Interpretation.** Part of CA's lead is probably structural rather than archaeological. A mean ceramic date
  is a weighted average of ware dates over the same count proportions that CA projects linearly, so on this
  ground truth CA is favoured by construction. Zuni is therefore a conservative test for every other method.
- **Among the criteria, global beats local.** The inertia optimum beats the path optimum in 132 of 160
  non-tied instances (mean +0.13, Wilcoxon p ≈ 2·10⁻¹⁷). The gap widens with n: +0.06 at n = 8, +0.18 at n = 20.
- **Annealing the full one-hot QUBO is not competitive** (|τ_b| 0.42–0.74; 1.6–9 % above the inertia optimum, and up to 18 % above the path optimum for the path QUBO). Feasibility
  constraints dominate its landscape.
- **Q-LNS against the matched-shot random-window control (inertia).** On these instances XY-QAOA windows do
  better than random windows:

  | n | Q-LNS reaches the exact inertia optimum | Random-sampling LNS |
  |---|---|---|
  | 8 | 94 % | 42 % |
  | 12 | 92 % | 22 % |
  | 16 | 92 % | 16 % |
  | 20 | 88 % | 12 % |

  This comparison counts only the 32 sampling shots and not the per-window training. Section 5b makes it cost-fair.
""",

    mixers=r"""
**XY-mixer vs X-mixer.** On gate-level 16-qubit circuits (n = 4), the standard X-mixer QAOA puts almost all of its
probability on invalid bit strings. P(valid) is 0.0004–0.07, so P(optimal) is below the 2/4! ≈ 0.083 of
random guessing at every depth. The XY swap mixer keeps P(valid) = 1 by construction and reaches P(optimal) =
0.16–0.53, which is 1.9–6.4× the random-valid baseline. It costs 3.4× more CNOTs per layer (576 vs 168). The CNOT
counts of the compiled circuits equal our closed-form count for all 24 circuits, so the gate counts used for
larger n are exact.
""",

    full=r"""
**Whole datasets up to n = 10 (100 qubits).** Because the swap mixer stays inside the n!-dimensional valid
subspace, the full circuits can be simulated exactly.

- **Enrichment.** Every instance beats random sampling of valid orderings.
- **Inertia vs path.** The size of the gain depends sharply on the objective:

  | Dataset | Objective | Enrichment at the largest p |
  |---|---|---|
  | Merzbach (n = 8) | inertia | 1,747× |
  | Merzbach (n = 8) | path | 5.7× |
  | Nelson (n = 10) | inertia | 686× |
  | Nelson (n = 10) | path | 281× |

  The global objective gives a smoother landscape that shallow QAOA can exploit. That is a second reason, beyond
  archaeological accuracy, to prefer it.
- **Absolute probabilities stay small.** Nelson at p = 3 needs about 12,000 shots (inertia) to 30,000 shots (path)
  for 99 % confidence of sampling the optimum once. This is an empirical characterisation, not a speed-up: Held–Karp
  solves the same instances in milliseconds.
""",

    scaling=r"""
**Scaling (n = 4–9, random Zuni sub-problems).**

- **Inertia.** The median enrichment over random valid orderings *grows* with n, from about 3× at n = 4 to about
  74× at n = 9 (p = 3).
- **Path.** The enrichment stays flat at about 4–7×.
- **Absolute probabilities.** Under both objectives, the probability of sampling the optimum still falls roughly as
  1/n!. Fixed-depth QAOA alone therefore cannot solve large seriation problems. This motivates the decomposition in
  Section 5, where the quantum solver only ever sees windows of k ≤ 7 assemblages (≤ 49 qubits).
""",

    noise=r"""
**Noise (gate-level Pauli trajectories at n = 4, plus an error budget for larger n).**

- **XY circuits degrade faster.** They are deeper and leak out of the valid subspace under noise. At p₂ = 10⁻³ the
  share of valid outputs falls to 0.19–0.54.
- **Post-selection recovers most of the advantage.** Invalid bit strings are detectable, so discarding them keeps
  P(optimal | valid) at 0.21–0.45 up to p₂ = 10⁻³, against 0.083 for random guessing.
- **Without post-selection the advantage is lost.** At p₂ = 3·10⁻³ the raw P(optimal) of every circuit falls below
  random.
- **Error budget.** We fitted the decay to the trajectories (fidelity ≈ exp(−λ·p₂·CNOTs), λ = 1.21). Scaling with that
  fit, the break-even two-qubit error rate for n = 8–10 is 3·10⁻⁵–3·10⁻⁴. That is one to two orders of magnitude below
  current hardware (≈ 10⁻³).
""",

    qlns=r"""
**Q-LNS on 16–77 assemblages.** Each window re-orders k consecutive assemblages with XY-QAOA (k² ≤ 49 qubits,
32 shots after training). The method keeps the result only if the full objective improves.

- **From a spectral start (inertia).** Q-LNS reaches the best value known from 300-restart classical local search,
  with a gap of 0–0.06 %, on all five large datasets. Bornholm and Münsingen are 77 and 59 assemblages, whereas full
  QUBO encodings would need 5,929 and 3,481 qubits.
- **Window sampling.** A trained window circuit samples the optimal window order with probability 0.09 (k = 6),
  against 1/720 for a random window.
- **Matched-shot random control.** End to end on these five datasets, it does about as well (gap 0–0.08 %),
  and so does exact window enumeration. On the 200 Zuni instances, per-window-trained Q-LNS reached the best value
  far more often than 32 random samples (88–94 % against 12–42 %). That comparison ignores the training cost,
  however, and Section 5b redoes it at matched cost.
- **From random starts.** Every window solver gets trapped (Zuni inertia gap up to 11.7 %). Path-objective Q-LNS
  stays 6–69 % above the path optimum on average over starts.

The window decomposition, not the quantum solver, is what makes full-size problems tractable. We claim feasibility
and solution quality, not speed: Q-LNS took 10–520 s of simulation, the classical controls well under a second.
""",

    apps=r"""
**Application cases without ground truth.** For Münsingen-Rain, Mississippi and Tell el-Far'ah South we report the
inertia-optimal sequence and how well it agrees with CA. High agreement means the proposed chronology does not hinge
on the method. Low agreement flags datasets where the archaeologist should inspect the disputed assemblages.
""",

    limits=r"""
**Limitations.**

1. **No quantum speed-up.** Classical exact solvers, local search and CA are faster on every instance, and CA remains
   the most accurate method on Zuni.
2. **Simulation only.** All QAOA results are exact simulations, either of the full state vector (n = 4) or of the valid
   subspace (n ≤ 10). Hardware runs are future work, and the noise study shows they need two-qubit error rates
   ≤ 10⁻⁴ without post-selection.
3. **Ground truths are imperfect.** Mean ceramic dates and typological phases are themselves estimates, and the
   Bornholm truth is partly circular.
4. **One dissimilarity per data type.** We use Brainerd–Robinson for counts and Jaccard for incidence. The sensitivity
   check shows that Jaccard on count data and χ² on Zuni lower accuracy, so the choice matters and is reported.

**Reproducibility.** Data are fetched from CRAN (archdata 1.2-1, folio 1.5.1) with SHA-256 checks. All seeds are fixed
(2026), the package has 26 unit tests (including subspace-vs-gate-level equality), and `requirements.txt` pins every
version. The experiments take about 4 CPU-hours on a 10-core laptop.
""",

    fair=r"""
**Cost-fair comparison (E6).** Every solver is now charged all its cost-function queries.

**Per-window training is not worth its cost.** Training XY-QAOA on each window costs a median of about 41,000
queries per window. That is a lower bound: 100 shots per expectation value and a two-term parameter shift per
angle. It is 57× the 720 queries of *exhaustively enumerating* the window. With that budget, random sampling
reaches the best inertia value as often as exact enumeration (98 % from the spectral start), which is more often
than the trained circuit itself (91.5 %). The E2 comparison against 32 random samples therefore overstated the
quantum contribution, and we withdraw that claim.

**Transferred angles keep the advantage at equal cost.** One set of angles is trained once on 30 windows from
the three application datasets, which share no data with Zuni. The one-off training costs 1.2 million queries.
Reused unchanged, every window then costs 32 shots, the same as the classical controls. The window circuit
samples the optimal order with probability 0.037, which is 26× the 1/720 of random sampling.

Share of the 200 Zuni sub-problems where each solver reaches the best inertia value (McNemar tests use the 200
paired sub-problems):

| Start | Transferred-angle XY-QAOA (32 shots) | Random sampling (32) | Classical local search (32) | Exact enumeration (720) |
|---|---|---|---|---|
| Spectral order | 95 % | 23 % (McNemar p ≈ 10⁻⁴⁰) | 96 % (p = 0.77) | 98 % |
| Random order | 48.5 % | 6 % (p ≈ 10⁻²⁴) | 37 % (p = 3·10⁻⁴) | 52.5 % |

So at a matched budget of 32 queries per window, transferred-angle XY-QAOA does almost as well as exhaustive
window enumeration. It significantly beats both a random sampler and a simple classical local search when the
start is poor. From a good start, the local search is just as good.

On the five full-size datasets, all window solvers end within 0.1 % of each other on four of them. On Zuni from
random starts, every window solver is trapped (≈ 7.6 %), so the start ordering matters more than the window solver.

**What we claim.** Each window query of the quantum sampler is more informative than a classical query. We do
not claim end-to-end speed: the classical solvers run in milliseconds, and the one-off angle training is not
free.
""",

    baselines=r"""
**Stronger baselines (E7).** These use the same 200 Zuni sub-problems, the inertia criterion and k = 6.

**Window solvers from a random start.** Transferred-angle XY-QAOA with 32 shots reaches the best inertia value
in 48.5 % of sub-problems.

| Window solver | Queries per window | Reaches the best value | McNemar p vs XY-QAOA |
|---|---|---|---|
| XY-QAOA, transferred angles | 32 | 48.5 % | – |
| Stochastic local search | 32–512 | 37–39 % | p ≤ 0.003 at every budget |
| Steepest descent | 32–512 | 38–40 % | p ≤ 0.011 at every budget |
| Simulated annealing | 32 / 64 | 33.5 % / 44 % | 3·10⁻⁶ / 0.14 |
| Simulated annealing | 128 | 50.5 % | 0.42 (not significant) |
| Simulated annealing | 256–512 | 52.5–53 % | 0.01–0.04 (SA better) |
| Exact enumeration | 720 | 52.5 % | – |

The two descent searches plateau because they get stuck in local minima of the window. Simulated annealing
matches the 32-shot circuit only at about 128 queries, so the best classical window heuristic needs roughly 4×
as many cost queries. From the spectral start, steepest descent and local search match XY-QAOA (95–96 %,
not significant).

**Grover mixer vs XY mixer** (same training protocol and instances as E3).

- **Whole problems.** The Grover mixer's median enrichment is flat at 6–13× from n = 4 to 9 under both
  criteria. The XY mixer's inertia enrichment grows to 74× at n = 9; on Merzbach the XY mixer gives 1,747× and
  the Grover mixer 6×.
- **Path criterion.** The Grover mixer is slightly better than XY under path (8–13× against 5–7×).
- **Interpretation.** The Grover mixer cannot tell apart orderings of equal cost and ignores neighbourhood
  structure. The XY swap mixer exploits the smooth inertia landscape.
- **As a window solver** with transferred angles, the Grover mixer is clearly worse than XY: P(optimal window) is
  0.011 against 0.037, and it reaches the best value in 36 % against 48.5 % of sub-problems (p = 2·10⁻⁵).
- **Gate cost.** The Grover mixer also needs a permutation-state preparation in every layer.

**Whole-problem classical baseline.** Simulated annealing directly on orderings reaches the best-known inertia
value on all five full-size datasets and, on Zuni sub-problems, gets within 0.01 % on average. The poor results
of annealing the one-hot QUBO (Section 2d) therefore come from the penalty encoding, not from annealing itself.
Classically, the whole inertia problem at n ≤ 77 is easy.

**What this leaves.** At a matched per-window budget, transferred-angle XY-QAOA uses its queries about 4× more
efficiently than the best classical window heuristic tested. That is a query-efficiency result on small windows,
not a claim of end-to-end advantage.
""",

    landscape=r"""
**Why the XY mixer prefers the inertia criterion (E8).** For each of the 106 Zuni instances in the scaling study
(n = 4–9, path and inertia), we computed landscape statistics of the criterion over all n! orderings. They are
measured on the swap graph, which is exactly the set of moves the XY mixer makes.

- **Inertia is smoother.** On the swap graph its landscape is smoother than path's: the cost autocorrelation
  between swap neighbours at n = 9 is 0.70 against 0.58 (panel a).
- **Inertia has fewer local minima,** 2–6× fewer than path at n = 7–9 (panel b). The linear criterion behaves
  almost exactly like inertia.
- **Within each n, the XY mixer tracks this structure.** Its enrichment rises with fitness–distance correlation
  (partial Spearman r = 0.34, p = 4·10⁻⁴) and falls with the share of local minima (r = −0.25, p = 0.013).
- **The Grover mixer shows no such dependence** (r = 0.11 and −0.03, both not significant). It sees only the
  distribution of cost values, not which orderings are neighbours.
- **Neither mixer benefits from a denser set of near-optimal orderings.** The XY enrichment's negative
  correlation with it (r = −0.20, p = 0.04) is probably because the baseline then rises faster.

So a global criterion such as inertia makes the landscape more funnel-shaped on the swap graph, and the XY swap
mixer, whose moves are exactly those swaps, turns that structure into higher probability on the optimum. This
explains the diverging scaling in Fig 4. The same structure helps classical swap-based local search, which is
why the window results of Section 5c are a query-efficiency gain and not an exponential one.

**Caveat.** These correlations are observational, from 106 instances of one dataset.
""",

    hardware=r"""
**Compiled for a real device (E9).** The XY-QAOA circuits were compiled for IBM Fez (Heron r2, native CZ gates,
heavy-hex connectivity) and sampled 1,024 times with that device's calibrated noise model. The angles were trained
noise-free. A device run starts from one valid ordering (X gates only), because preparing the uniform
superposition would cost more than the QAOA itself.

**n = 3 (9 qubits), depth 1, ≈ 500 CZ gates after routing.** About 20 % of shots are valid orderings, 17× the
1.2 % of uniformly random bit strings. Among valid shots, the optimal order appears 57–59 % of the time on three of
the four sub-problems, against 33 % for a random valid guess (binomial p < 10⁻⁴; about 200 valid shots each).
On Boves the noise-free circuit is itself no better than random (0.35), and the device result follows it (0.30).

**n = 3, depth 2 (≈ 1,050 CZ).** Only about 4 % of shots are valid, and the advantage is significant on two of
the four sub-problems.

**n = 4 (16 qubits), depth 1, ≈ 2,300 CZ.** No valid ordering appeared in 1,024 shots on any sub-problem: the
output is indistinguishable from noise. Even noise-free, the basis-state start makes depth-1 XY-QAOA no better
than random at n = 4 (P(optimal) ≈ 0.07 against 0.083). The uniform-superposition start of the simulation study
is therefore essential, and it is not yet affordable on hardware.

**Reading.** Current hardware supports a proof of principle at n = 3 only. This matches the error budget of
Section 4: break-even needs p₂ ≈ 10⁻⁴ or lower at n ≥ 8, an order of magnitude below today's best two-qubit
gates. The same script runs on real IBM hardware with the user's own account
(`python e9_hardware.py --ibm ibm_fez`).
""",

    theory=r"""
**Proposition 1 (sufficient penalty).** All couplings of the seriation QUBO are non-negative; for the global
criteria this holds because h is shifted. Write H(x) = A·P(x) + C(x) + c₀, where P counts squared row and column
violations (an integer, 0 exactly on valid orderings and ≥ 1 otherwise) and C(x) ≥ 0.

If A > C(π) for any valid ordering π, then every infeasible x has H(x) ≥ A + c₀ > H(π). So every global minimiser
is a valid ordering, and its energy equals the criterion optimum. `qubo.penalty_bound` computes the bound from the
spectral ordering. Exhaustive enumeration of all 2^(n²) states for n = 3, 4 and three criteria confirms it
(unit test).

The review's distinction matters here: a penalty that guarantees correctness is not the penalty that is best for
search (Section 5d).

**Proposition 2 (mixer connectivity).** The full swap mixer applies every transposition of two positions. The
adjacent mixer applies only the transpositions (t, t+1). Both sets generate the symmetric group, so the graph
their moves induce on the n! orderings is connected, and the XY-QAOA can reach every ordering. Breadth-first
search over the implemented partner maps confirms this for n = 3–7 (unit test).

**Noise-model verification.** Two unit tests check the noise code:

- The Pauli-trajectory average converges to the exact density-matrix depolarising channel (Kraus form, PennyLane
  `default.mixed`) within 4 standard errors, on a circuit where noise changes the output by more than 0.01.
- The readout model equals the tensor product of independent bit-flip channels exactly.

The E4 simulation is therefore described precisely as trajectory sampling of the depolarising channel, followed
by an exact probability-level readout channel. It is not shot-level hardware sampling; E9 and E13 provide that.
""",
    mixer_design=r"""
**Mixer design and start state (E10, 50 Zuni instances, n = 4–8).**

- **Adjacent vs full mixer.** The adjacent swap mixer, which only swaps neighbouring positions, needs 1.8–3.3×
  fewer two-qubit gates per layer than the full swap mixer. At equal depth it finds the optimum less often. At an
  equal two-qubit-gate budget the two are statistically indistinguishable: adjacent at depth 2 against full at
  depth 1 wins 59 of 100 paired instances, with a median ratio of P(optimal) of 1.1–1.6 at n = 5–7 (Wilcoxon
  p = 0.38). The adjacent mixer is therefore the better hardware choice, but it is not a new algorithmic
  advantage.
- **Start state.** Starting from one valid ordering, which hardware can prepare with X gates, fails. When the
  start is the spectral ordering and that ordering is not already optimal, energy-based training keeps the start
  (the mixer angles go to zero) and P(optimal) stays near 0. A random start ordering does no better.
- **What this means.** The uniform superposition over orderings is essential. Its efficient preparation is the
  main open engineering problem, which matches the n = 4 device result of E9.
""",
    tts=r"""
**Classical time-to-solution (E12).** Cost queries are needed to find the optimum with 99 % probability, on the
53 E3 scaling instances. The classical heuristics (simulated annealing, tabu search and parallel tempering, all
working on orderings) run 50 times per budget.

XY-QAOA is counted at its most favourable: ideal circuits, with training and state preparation excluded.

- **Small problems.** At n = 4–5 it needs the fewest queries: 15 and 39 shots under inertia, against 18 and 50 for
  tabu search.
- **Crossover.** From n ≈ 6–7 the classical heuristics take over.
- **n = 9.** Under inertia, XY-QAOA needs about 11,300 shots against about 1,500 for the best heuristic; under
  path, about 164,000 against about 3,600.

The quantum query count grows much faster with n than the classical one, so there is no quantum advantage in
this sense, even before training costs.
""",
    penalty=r"""
**Penalty sensitivity of QUBO annealing (E12).** Four full datasets and 10 Zuni n = 8 instances were annealed
with A = f × the Proposition-1 bound:

- **f ≤ 0.1:** no valid reads at all.
- **f = 0.25:** inertia 87 % valid reads, path 13 %.
- **f ≥ 0.5:** 100 % valid reads.
- **Solution quality falls as A grows** above that point. At the provable bound (f = 1) the best ordering is on
  average 4.5 % (inertia) and 11 % (path) above the optimum. At f = 2 it is 5 % and 16 %.

The heuristic rule used in E1 gives the smallest gaps (2.4–2.7 %) at the price of some invalid reads.
Correctness and searchability pull in opposite directions; this is why we report both.
""",
    difficulty=r"""
**Harder versions of the real datasets (E14; no synthetic data).** Difficulty was raised by thinning the sherd
counts and by dropping artefact types.

- **Nelson.** The path optimum's lead over CA disappears as samples shrink: from 0.911 at full counts to 0.704 at
  5 % of the sherds, where all methods are about equal. The inertia optimum declines more smoothly
  (0.867 → 0.701).
- **Zuni.** The path optimum is poor at every sample size (0.22–0.54). CA and inertia degrade together
  (0.95 → 0.74 and 0.87 → 0.68).
- **Dropping types.** With 25 % of types removed, inertia stays the most accurate method (0.879, against 0.862 for
  CA). With half the types removed, all methods converge (0.75–0.79).

The local path criterion is the least robust to sparse data. That supports using a global criterion as the
default.
""",
    stability=r"""
**Stability (E11).**

**Many sub-problems instead of one hand-picked subset.** We used 18 random 4-assemblage sub-problems (3 from each
ground-truth dataset), both criteria and depth p ≤ 3.

- **XY beats X everywhere.** The XY mixer beats the X mixer in all 36 paired comparisons (Wilcoxon p ≈ 3·10⁻¹¹).
- **The X mixer never beats random guessing.** It keeps P(valid) ≤ 0.13 under path and below 10⁻³ under inertia,
  where the penalty dominates the normalised cost layer. Its P(optimal) is at most 0.05, against the 2/4! = 0.083
  baseline.
- **XY at depth 3** reaches a mean P(optimal) of 0.53 (range 0.14–1.0) and beats the baseline on every
  sub-problem.

**Training restarts.** Random restarts change XY's P(optimal) noticeably (s.d. up to 0.16 on a subset). For whole
datasets, 20 random restarts per configuration (Compiègne, Merzbach, Boves; depth 3) give:

| Dataset, criterion | Mean P(optimal) over 20 restarts (s.d.) | Grid-search start (E3) |
|---|---|---|
| Compiègne, inertia | 0.36 (0.05) | 0.35 |
| Compiègne, path | 0.25 (0.16) | 0.15 |
| Merzbach, inertia | 0.061 (0.016) | 0.057 |
| Merzbach, path | 0.0043 (0.0045) | 0.0002 |
| Boves, inertia | 0.0088 (0.0042) | 0.0065 |
| Boves, path | 0.0024 (0.0033) | 0.0002 |

The single grid-search start of E3 always landed at the bottom of the restart range. **The E3 values are
therefore conservative lower bounds.** The main comparison does not depend on the start: inertia beats path on
every dataset, by a factor of 1.4–14 in mean P(optimal).
""",
    noise_aware=r"""
**Noise-aware training (E13).** Setup: n = 3 sub-problems of Merzbach and Nelson, depth 1–2, the hardware start
state, and the E4 depolarising and readout model simulated exactly as a density matrix. COBYLA minimised the
post-selected expected cost directly under noise (40 evaluations, starting from the noise-free angles).

- **No measurable gain.** Over all 8 cases (2 datasets × 2 depths × p₂ = 10⁻³ and 3·10⁻³), P(optimal) changes by
  at most 0.002, and P(optimal | valid) by at most 0.008.
- **Why.** Depolarising noise contracts the output towards uniform without moving the optimal angles, so
  noise-free training followed by noisy execution is adequate under this noise model.
- **Depth matters more than training.** At p₂ = 3·10⁻³, depth 1 beats depth 2 in raw P(optimal) (0.35 against
  0.21–0.24), because the extra layer costs more fidelity than it adds.
- **Untested here.** Coherent errors and crosstalk could make noise-aware training useful; they are outside this
  model.
""",
)