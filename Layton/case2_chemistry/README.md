# Case 2 · Quantum simulation of "bronze disease" chemistry

*2026-11-29 · Code: `chem_common.py`, `classical_refs.py`, `vqe.py`, `resource_estimate.py`, `summarize.py` ·
Results: `results/` · Supports scope memo §6, Case 2*

## Question

Archaeological copper and bronze objects can suffer "bronze disease": a cycle of corrosion driven by copper(I)
chloride (nantokite, CuCl). With moisture and oxygen, CuCl turns into copper(II) hydroxychlorides (the
paratacamite and atacamite group), which crack and powder the object. Conservators fight it by drying the object
and treating it with inhibitors such as benzotriazole (Scott, 2000).

The electronic structure of copper–chlorine species, with partly filled copper 3d shells and chloride
charge-transfer states, is the kind of strongly correlated chemistry where quantum computers are expected to help
most.

This case asks two questions on two small molecular models:
1. **Today:** does a simulated VQE add anything beyond classical methods?
2. **With fault tolerance:** what would quantum phase estimation (QPE) cost for active spaces too large to solve
   exactly classically?

The models are:
- **CuCl**, the molecular unit of nantokite;
- **[CuCl₄]²⁻**, a copper(II) chloro-complex standing in for Cu(II) chloride corrosion chemistry.

## Answer

**This is the most credible case for quantum computing among the three, but only with fault tolerance, and only
for a narrow piece of the chemistry.**

1. **Today (VQE): no added value.**
   - In the active spaces a near-term device could handle (8–12 qubits), VQE reproduces the exact active-space
     energy to within 0.05 mHa at every bond length.
   - Exact classical CASCI gets the same number in 0.01–0.16 s.
   - On hardware, each VQE energy evaluation would need about 5–36 million shots for chemical accuracy (naive
     estimate). The circuits have 268–1,422 two-qubit gates, far beyond current error rates.
   - These small active spaces also capture only a sliver of the physics. Their correlation energy is 0.04–23 mHa,
     against about 420 mHa that CCSD(T) recovers in 0.6 s over all valence electrons.

2. **With fault tolerance (QPE): a real but narrow window.**
   - For active spaces beyond the classical exact limit, double-factorized QPE needs about 1,400–5,100 logical
     qubits and 1.5 × 10⁹ – 3.8 × 10¹⁰ Toffolis.
   - At 10 µs per Toffoli that is **4 hours to 4.5 days**, on about 2.4–11 million physical qubits (data only).
   - The cost grows polynomially, while exact classical CI grows combinatorially. So this is a genuine asymptotic
     advantage over *exact* methods, unlike Cases 1 and 3.

3. **The caveats are large:**
   - **Classical approximations compete.** Methods such as CCSD(T), DMRG and selected CI are not exact but often
     accurate enough. Lee et al. (2023) find no evidence yet of a generic exponential quantum advantage for
     ground-state chemistry.
   - **QPE needs a good starting state.** It must start from a state that overlaps well with the true ground state,
     which is not guaranteed for strongly correlated systems.
   - **Real corrosion happens on surfaces and in solids,** not in isolated molecules. Moving to periodic models
     raises the cost to 2,292–38,598 logical qubits and about 10¹³–10¹⁶ T gates (Nguyen et al., 2026; rapid review
     A1).
   - **The archaeological payoff is indirect.** Conservation practice rests on experiment, and a more accurate
     CuCl energy is unlikely to change a treatment decision on its own.

### VQE vs exact active-space solution (CuCl, def2-SVP orbitals; `results/vqe.csv`)

| r (Å) | Active space | Qubits | Parameters | VQE error vs CASCI (mHa) | VQE simulation (s) | CASCI (s) | Pauli terms | Naive shots for 1.6 mHa | 2-qubit gates |
|---|---|---|---|---|---|---|---|---|---|
| 2.05 | (4e,4o) | 8 | 26 | 0.000 | 0.03 | 0.008 | 105 | 4.8 × 10⁶ | 268 |
| 3.0 | (4e,4o) | 8 | 26 | 0.000 | 0.13 | 0.007 | 193 | 6.5 × 10⁶ | 268 |
| 4.5 | (4e,4o) | 8 | 26 | 0.001 | 0.19 | 0.007 | 193 | 6.9 × 10⁶ | 268 |
| 2.05 | (6e,6o) | 12 | 117 | 0.052 | 1.0 | 0.16 | 755 | 3.4 × 10⁷ | 1,422 |
| 3.0 | (6e,6o) | 12 | 117 | 0.026 | 1.1 | 0.09 | 755 | 3.6 × 10⁷ | 1,422 |
| 4.5 | (6e,6o) | 12 | 117 | 0.005 | 2.0 | 0.04 | 755 | 3.6 × 10⁷ | 1,422 |

At the stretched bond (4.5 Å), Hartree–Fock is 22.6 mHa above the exact active-space energy. This is the
multireference regime where single-reference methods start to struggle: CCSD(T) − CCSD grows from 14 mHa at
equilibrium to 51 mHa at 4.5 Å (`results/classical_refs.csv`). That makes it the motivating case for quantum
methods. Even so, the active space needed here is tiny and classically trivial.

### Fault-tolerant QPE (double factorization, chemical accuracy; `results/resource_estimate.csv`)

| System (basis) | Active space | Determinants | Logical qubits | Toffolis | Run time at 1 / 10 / 100 µs per Toffoli | Physical qubits (data, d) | Beyond exact classical? |
|---|---|---|---|---|---|---|---|
| CuCl (def2-TZVP) | (20e,20o) | 3.4 × 10¹⁰ | 994 | 7.0 × 10⁸ | 12 min / 2.0 h / 20 h | 1.4 M (d = 27) | no |
| CuCl | (30e,30o) | 2.4 × 10¹⁶ | 1,417 | 3.3 × 10⁹ | 55 min / 9.1 h / 3.8 d | 2.4 M (d = 29) | **yes** |
| CuCl | (30e,40o) | 1.6 × 10²¹ | 3,445 | 7.5 × 10⁹ | 2.1 h / 21 h / 8.7 d | 6.6 M (d = 31) | **yes** |
| CuCl | (30e,60o) | 2.8 × 10²⁷ | 5,090 | 3.8 × 10¹⁰ | 11 h / 4.4 d / 44 d | 11.1 M (d = 33) | **yes** |
| [CuCl₄]²⁻ (def2-SVP) | (33e,25o) | 2.2 × 10¹² | 2,205 | 1.5 × 10⁹ | 25 min / 4.1 h / 1.7 d | 3.7 M (d = 29) | **yes** |
| [CuCl₄]²⁻ | (33e,35o) | 1.8 × 10¹⁹ | 3,033 | 3.6 × 10⁹ | 1.0 h / 10 h / 4.2 d | 5.8 M (d = 31) | **yes** |
| [CuCl₄]²⁻ | (33e,50o) | 4.8 × 10²⁵ | 4,268 | 1.7 × 10¹⁰ | 4.6 h / 1.9 d / 19 d | 8.2 M (d = 31) | **yes** |

- **"Beyond exact classical"** means more determinants than the largest conventional CI calculation reported: a
  single CI iteration in a (24e,24o) space with 9.1 × 10¹¹ determinants (Vogiatzis et al., 2017).
- **Physical qubits** use the same surface-code model as Case 1 (10⁻³ physical error, 1 µs cycle, 1 % failure
  budget), and exclude magic-state factories.
- **Odd point in the full results file:** the [CuCl₄]²⁻ (33e,17o) space has only 17 determinants, because it is
  nearly full. It is a trivial space and is not shown above.

![Exact classical cost vs fault-tolerant QPE time as the active space grows](results/fig_case2.png)

### What this means for the paper (criteria C1–C5)

- **C1, classical difficulty.** It is genuinely hard *only for exact methods*. Exact CI hits its wall at about 24
  orbitals. Approximate methods (CCSD(T) in under a second here; DMRG and selected CI for larger spaces) remain the
  real competition, and the paper should say so.
- **C2, type of speedup.** QPE is polynomial in the number of orbitals, where exact CI is combinatorial. This is the
  only case of the three with a credible asymptotic advantage, though Lee et al. (2023) caution that it is not
  generically exponential once classical approximations are counted.
- **C3, resources.** Thousands of logical qubits, 10⁹–10¹⁰ Toffolis and millions of physical qubits: hours to days
  per energy point on a machine that does not yet exist. Periodic surface models cost orders of magnitude more
  (Nguyen et al., 2026).
- **C4, input/output.** Cheap. The Hamiltonian is a classical input of a few million numbers, and the output is a
  single energy. But a reaction profile needs many points.
- **C5, archaeological payoff.** Indirect. Better copper-chloride energetics could inform inhibitor design or how
  corrosion products form, but conservation decisions rest on experiment and are rarely limited by the accuracy of
  quantum chemistry.

## Method

- **Geometry and basis.**
  - CuCl along the Cu–Cl stretch (1.85–4.5 Å; equilibrium about 2.05 Å).
  - [CuCl₄]²⁻ in D₂d symmetry (Cu–Cl 2.25 Å, flattened 30° from tetrahedral), doublet, with ROHF orbitals.
  - These are model geometries, not optimised.
  - Bases: def2-SVP, and def2-TZVP for the larger CuCl spaces.
- **Classical methods** (PySCF 2.15, installed into a local `.venv` in this folder):
  - RHF and ROHF;
  - frozen-core CCSD and CCSD(T);
  - CASCI and CASSCF in (4,4), (6,6) and (10,10) spaces.
- **Hamiltonian conversion.** Active-space integrals are converted to a qubit Hamiltonian (Jordan–Wigner) in
  PennyLane 0.45. This was checked: the lowest eigenvalue in the correct particle sector matches PySCF's CASCI
  energy to 6 × 10⁻¹² Ha.
- **VQE:**
  - ansatz: Hartree–Fock state plus all spin-conserving single and double excitations (`AllSinglesDoubles`);
  - simulation: noiseless statevector (lightning.qubit, adjoint gradients), optimised with L-BFGS-B;
  - shot estimate: (λ/ε)², where λ is the Hamiltonian 1-norm. This is an upper bound; grouping Pauli terms would
    reduce it by a modest constant factor.
- **QPE estimate:** `qml.estimator.DoubleFactorization` at 1.6 mHa target error. It implements the
  double-factorization costing of von Burg et al. (2021), as refined by Lee et al. (2021). The chemist-notation and
  PennyLane-notation inputs give the same estimate.

### Limits
- These are molecular models. Real nantokite, paratacamite and the inhibitor–metal interface are solids and
  surfaces in water.
- Active spaces are built from canonical orbitals around the Fermi level, not chemically chosen or optimised. The
  QPE costs depend on that choice through λ.
- QPE costs assume a good initial state and cover a single energy. They exclude repeated runs, the cost of
  preparing the initial state, and factory and routing overheads.
- VQE results are noiseless, so they are optimistic for hardware.

## Reproduce

```bash
cd Layton/case2_chemistry
python3 -m venv --system-site-packages .venv && .venv/bin/pip install --only-binary=:all: pyscf
.venv/bin/python chem_common.py        # checks the integral conversion against PySCF CASCI
.venv/bin/python classical_refs.py     # RHF, CCSD(T), CASCI and CASSCF along the CuCl stretch (~5 min)
.venv/bin/python vqe.py                # simulated VQE, 8 and 12 qubits (~1 min)
.venv/bin/python resource_estimate.py  # double-factorized QPE estimates (~2 min)
.venv/bin/python summarize.py          # physical qubits and figure
```

## References (checked against Crossref and Semantic Scholar on 2026-11-29)

- Lee, J., Berry, D. W., Gidney, C., Huggins, W. J., McClean, J. R., Wiebe, N., & Babbush, R. (2021). Even more efficient quantum computations of chemistry through tensor hypercontraction. *PRX Quantum, 2*, 030305. https://doi.org/10.1103/PRXQuantum.2.030305
- Lee, S., Lee, J., Zhai, H., Tong, Y., Dalzell, A. M., Kumar, A., … Chan, G. K.-L. (2023). Evaluating the evidence for exponential quantum advantage in ground-state quantum chemistry. *Nature Communications, 14*, 1952. https://doi.org/10.1038/s41467-023-37587-6
- Nguyen, N., Watts, T. W., Link, B., Williams, K. S., Sanders, Y. R., Elman, S. J., … Holmes, A. (2026). Quantum computing for corrosion simulation: Workflow and resource analysis. *npj Quantum Information*. https://doi.org/10.1038/s41534-025-01171-1
- Reiher, M., Wiebe, N., Svore, K. M., Wecker, D., & Troyer, M. (2017). Elucidating reaction mechanisms on quantum computers. *PNAS, 114*(29), 7555–7560. https://doi.org/10.1073/pnas.1619152114
- Scott, D. A. (2000). A review of copper chlorides and related salts in bronze corrosion and as painting pigments. *Studies in Conservation, 45*(1), 39–53. https://doi.org/10.1179/sic.2000.45.1.39
- Vogiatzis, K. D., Ma, D., Olsen, J., Gagliardi, L., & de Jong, W. A. (2017). Pushing configuration-interaction to the limit: Towards massively parallel MCSCF calculations. *Journal of Chemical Physics, 147*, 184111. https://doi.org/10.1063/1.4989858
- von Burg, V., Low, G. H., Häner, T., Steiger, D. S., Reiher, M., Roetteler, M., & Troyer, M. (2021). Quantum computing enhanced computational catalysis. *Physical Review Research, 3*, 033055. https://doi.org/10.1103/PhysRevResearch.3.033055

The metadata retrieved gave only the first four or five authors of Lee et al. (2021), von Burg et al. (2021) and
Reiher et al. (2017); the remaining names were filled in from memory and need checking. Reiher et al. (2017) is
listed as background and is not cited in the text above.
