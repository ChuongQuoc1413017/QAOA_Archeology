# Case 1 · Fault-tolerant resource estimate for exact seriation

*2026-11-29 · Code: `classical_exact.py`, `estimate.py` · Results: `results/` · Supports scope memo §6, Case 1*

## Question

The near-term experiments in Case 1 (E1–E14) showed that QAOA cannot compete with classical seriation today. This
estimate asks the long-term question: **would a future error-corrected quantum computer running Grover search over
the n!/2 orderings ever find the exact optimum faster than the best exact classical algorithm?** And if so, at what
size, how fast, and on what machine?

## Answer

| Objective | Best exact classical method | Is quantum ever faster? |
|---|---|---|
| **path** (minimum Hamiltonian path) | Held–Karp DP, O(2ⁿn²) | **Never.** Even at the most favourable size (n = 4), quantum is ≥ 3.6 × 10³ times slower, and the gap grows with n. |
| **linear** (Hubert's linear criterion) | Subset DP, O(2ⁿn) (new here; see below) | **Never.** Quantum is ≥ 8.6 × 10³ times slower and gets worse with n. |
| **inertia** (≡ 2-SUM) | Full enumeration, O(n!·n). No subset DP is known; 2-SUM is NP-hard (George & Pothen, 1997). | **Only for n ≈ 16–19, and only when both machines take days to decades.** See below. |

For **inertia** against **one classical core**:

| Toffoli time | Crossover n | Quantum time at the crossover | Classical time at the crossover | Logical qubits | Total Toffolis |
|---|---|---|---|---|---|
| 1 µs (very optimistic) | 16 | 2.0 days | 4.4 days | 185 | 1.7 × 10¹¹ |
| 10 µs | 18 | 1.6 years | 4.1 years | 244 | 5.2 × 10¹² |
| 100 µs | 19 | 80 years | 83 years | 254 | 2.5 × 10¹³ |

Giving the classical side **1,000 cores** pushes the crossover to n = 21–24, where the quantum run takes 20 to 300,000
years. With 10⁶ cores it moves to n = 26–28, where the quantum run takes 10⁵ to 10⁸ years. Grover search does not
parallelise as well: splitting it over K machines saves only a factor √K (Zalka, 1999).

**The datasets** (inertia; quantum figures at 1 µs and 10 µs per Toffoli):

| Dataset | n | Exact classical (1 core) | Quantum, 1 µs / 10 µs | Logical qubits | Heuristic to best-known value (E1) |
|---|---|---|---|---|---|
| Compiègne | 5 | 0.7 µs | 0.02 s / 0.2 s | 78 | 0.009 s |
| Merzbach, Boves | 8 | 0.4 ms | 1.1 s / 11 s | 97 | 0.005–0.011 s |
| Nelson | 10 | 0.04 s | 26 s / 4.3 min | 136 | 0.005 s |
| Tell el-Far'ah | 16 | 4.4 days | 2.0 days / 20 days | 185 | 0.006 s |
| Mississippi | 20 | 1,700 years | 4.0 years / 40 years | 264 | 0.02 s |
| Zuni | 57 | 8 × 10⁶¹ years | 6 × 10³⁰ years / 6 × 10³¹ years | 757 | 0.17 s |
| Münsingen | 59 | 3 × 10⁶⁵ years | 4 × 10³² years / 4 × 10³³ years | 781 | 0.15 s |
| Bornholm | 77 | 4 × 10⁹⁸ years | 3 × 10⁴⁹ years / 3 × 10⁵⁰ years | 1,158 | 0.63 s |

![Time to the exact optimum: fault-tolerant Grover search vs exact classical solvers](results/fig_case1_runtime.png)

### What this means for the paper (criteria C1–C5)

- **C1, classical difficulty.**
  - Exact path and linear seriation are exponential but practical up to about n ≈ 25–30 on one machine, limited by
    the 2ⁿ memory.
  - Exact inertia seriation becomes impractical by n ≈ 15–17.
  - In every case, heuristics reach the best-known value in under 1 s.
- **C2, type of speedup.** Grover search is at best quadratic over *enumeration*. Against the dynamic programmes
  that exist for path and linear, it is not a speedup at all, because √(n!) grows faster than 2ⁿ for n ≥ 9.
- **C3, resources.** The only window where a quantum advantage exists, inertia at n ≈ 16–19, needs about 190–250
  logical qubits and 10¹¹–10¹³ Toffoli gates. At a 10 µs Toffoli time and 10⁻³ physical error rate, that means code
  distance 31–35, roughly 0.36–0.62 million physical qubits for data alone, and run times of days to decades.
- **C4, input/output.** The cost here is small: the dissimilarities are classical constants compiled into the
  circuit, and the output is a single ordering.
- **C5, archaeological payoff.** Case 1 already shows that the exact inertia optimum is no more accurate than
  correspondence analysis on Zuni (E2), and that heuristics reach it anyway. So even inside the window, a quantum
  computer would deliver nothing archaeologically new.

**One-sentence result:** for seriation, an error-corrected quantum computer running Grover search has no practical
advantage at any size. Its only theoretical advantage over exact enumeration is a narrow window (inertia, n ≈ 16–19)
where it needs days to decades of runtime, and classical heuristics solve the same instances in milliseconds.

## Method

### Classical baselines (measured, then fitted)
- **path:** `qseriate.classical.held_karp` (Numba), measured for n = 12–21.
- **linear:** a new subset DP (`classical_exact.linear_dp`), measured for n = 12–23. It rests on the cut
  identity Σᵢ<ⱼ dᵢⱼ|pᵢ − pⱼ| = Σₖ w(Sₖ), where Sₖ holds the first k units and w(S) is the total dissimilarity
  crossing the cut S. This turns the problem into a longest-path search over subsets, g(S) = w(S) + max₍ᵥ∈S₎
  g(S∖v). It was checked against brute force for n = 3–8.
- **inertia:** full enumeration with Heap's algorithm and O(n) updates per swap
  (`classical_exact.inertia_brute`), measured for n = 8–12 and checked against brute force.
- **Fitting:** each method's time is fitted as c·(work), using the three largest sizes measured. The constants
  come out at about 1.1–3.4 ns per unit of work on this machine (`results/classical_timings.csv`).
- **Caveat on inertia:** enumeration is the *weakest* reasonable exact method. A branch-and-bound solver would move
  the crossover to larger n.

### Quantum cost model (`estimate.py: qcost`)
- **Encoding.** Units are held in position registers pᵢ of b = ⌈log₂ n⌉ qubits each. The dᵢⱼ are classical
  constants with w = 16 fixed-point bits.
- **Primitive gate costs.** An m-bit addition or comparison costs about m Toffolis (Gidney, 2018).
  - Preparing a superposition of all orderings by unranking in the factorial number system: n²b.
  - Cost per pair of units:

    | Objective | Operations | Toffolis per pair |
    |---|---|---|
    | path | subtract, test whether equal to 1, add | 2b + W |
    | linear | subtract, absolute value, multiply by a constant and add | 2b + bW |
    | inertia | subtract, square, multiply by a constant and add | b + b² + 2bW |

  - W is the accumulator width.
- **One Grover iteration** = compute the cost, compare it with a threshold, uncompute the cost, and reflect about
  the start state.
- **Number of iterations:** (π/4)√(n!/2). This assumes the optimal value is known in advance and exactly two
  orderings are marked, an ordering and its reverse (Boyer et al., 1998). Without a known threshold, minimum-finding
  (Dürr & Høyer, 1996) adds a constant factor.
- **Machine:** three Toffoli times (1, 10 and 100 µs per sequential Toffoli). Physical error 10⁻³, threshold 10⁻²,
  1 µs surface-code cycle, logical error per qubit per cycle 0.1·(p/pₜₕ)^((d+1)/2), and a 1 % total failure budget.
  Physical-qubit counts are 2d² per logical qubit and **exclude magic-state factories**. Babbush et al. (2021) give a
  detailed treatment of these overheads.

### Choices that favour the quantum side (so "no crossover" is robust)
- Iterations assume a known threshold; we do not pay the minimum-finding overhead.
- Preparing a superposition over non-power-of-two ranges is treated as free.
- Factory footprint, routing and the reaction-time limits beyond the stated Toffoli time are ignored.
- The classical side is one core running a simple solver.
- We do not cost the quantum dynamic-programming algorithm of Ambainis et al. (2019), which runs in O\*(1.728ⁿ)
  for TSP-type problems and so could apply to path. Its advantage over Held–Karp's 2ⁿ is only (2/1.728)ⁿ ≈ 1.157ⁿ.
  - That is about 8 × 10⁴ at n = 77, comparable to the 10³–10⁵ slowdown of an error-corrected Toffoli (1–100 µs)
    against a classical operation (about 1 ns). That comparison holds before the polynomial factors hidden in O\* are
    counted, and before the cost of the paper's model of computation (we believe it assumes quantum RAM; to be
    confirmed from the full text).
  - In any case, 1.728⁷⁷ ≈ 2 × 10¹⁸ steps at 10 µs each is about 6 × 10⁵ years, so exact path seriation at
    Bornholm's size is out of reach for both classical and quantum methods.
  - Treat this as an illustrative back-of-envelope argument, not a costed estimate.

### Limits of this estimate
- The cost model is a hand count at the level of primitive gates. It is not a compiled circuit, and the constants
  could be off by 2–10×. Because the crossover is set by n!-versus-√(n!) growth, a 10× error moves it by only about
  1–2 in n.
- Classical timings are from one machine (`results/classical_timings.csv`), and a faster CPU shifts the curves by a
  constant.
- The heuristic times are for reaching the **best-known** value. For n > 10 that value is not certified optimal.

## Reproduce

```bash
cd Layton/case1_resource_estimate
python classical_exact.py     # checks the exact solvers against brute force, n = 3-8
python estimate.py            # timings, quantum sweep n = 4-80, crossovers, dataset table, figure (~1-2 min)
```

## References (metadata checked against Crossref and arXiv on 2026-11-29)

- Ambainis, A., Balodis, K., Iraids, J., Kokainis, M., Prūsis, K., & Vihrovs, J. (2019). Quantum speedups for exponential-time dynamic programming algorithms. *Proceedings of the 30th ACM-SIAM SODA*. https://doi.org/10.1137/1.9781611975482.107
- Babbush, R., McClean, J. R., Newman, M., Gidney, C., Boixo, S., & Neven, H. (2021). Focus beyond quadratic speedups for error-corrected quantum advantage. *PRX Quantum, 2*, 010103. https://doi.org/10.1103/PRXQuantum.2.010103
- Bellman, R. (1962). Dynamic programming treatment of the travelling salesman problem. *Journal of the ACM, 9*(1), 61–63. https://doi.org/10.1145/321105.321111
- Boyer, M., Brassard, G., Høyer, P., & Tapp, A. (1998). Tight bounds on quantum searching. *Fortschritte der Physik, 46*(4–5), 493–505. https://doi.org/10.1002/(SICI)1521-3978(199806)46:4/5<493::AID-PROP493>3.0.CO;2-P
- Dürr, C., & Høyer, P. (1996). A quantum algorithm for finding the minimum. *arXiv:quant-ph/9607014*.
- George, A., & Pothen, A. (1997). An analysis of spectral envelope reduction via quadratic assignment problems. *SIAM Journal on Matrix Analysis and Applications, 18*(3), 706–732. https://doi.org/10.1137/S089547989427470X
- Gidney, C. (2018). Halving the cost of quantum addition. *Quantum, 2*, 74. https://doi.org/10.22331/q-2018-06-18-74
- Held, M., & Karp, R. M. (1962). A dynamic programming approach to sequencing problems. *Journal of the SIAM, 10*(1), 196–210. https://doi.org/10.1137/0110015
- Zalka, C. (1999). Grover's quantum searching algorithm is optimal. *Physical Review A, 60*, 2746. https://doi.org/10.1103/PhysRevA.60.2746

Page ranges and volume numbers were filled in from memory; check them before submission. Babbush et al.'s last two
authors were not in the metadata retrieved, so confirm the author list too.
