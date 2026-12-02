import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import nbformat as nbf
from d_common import new, md, code, SETUP

nb = new()
md(nb, r'''
# Case 2 in detail · Corrosion chemistry: can a quantum computer help explain "bronze disease"?

This is the long, step-by-step version of Case 2 of the *usefulness audit*. It explains:

1. **the archaeological / conservation problem**: bronze disease and why its chemistry matters;
2. **the "data"**: here not a table of finds but **molecular models**, built from atoms, geometries and basis sets;
3. **the computational problem**: solving the electronic Schrödinger equation, and why it is hard;
4. **the classical methods**: Hartree–Fock, coupled cluster, and exact solutions in an active space;
5. **the role of quantum computing**: turning orbitals into qubits, VQE today, phase estimation tomorrow;
6. **the benchmark**: what is compared to what;
7. **the results** and the **usefulness verdict**.

Of the three cases, this is the one where theory says quantum computers should help most. Simulating electrons is
what they were first proposed for (Feynman 1982).

**How the notebook runs.** The chemistry code needs PySCF, installed in a local environment
(`../../case2_chemistry/.venv`). Live cells call that environment through `subprocess`, so an ordinary Jupyter
kernel is enough. Everything else reads saved results from `../../case2_chemistry/results/`.
''')
code(nb, SETUP + r'''
import subprocess, textwrap
from math import comb
CASE = os.path.join(LAYTON, "case2_chemistry"); RES = os.path.join(CASE, "results")
VENV_PY = os.path.join(CASE, ".venv", "bin", "python"); HAVE_VENV = os.path.exists(VENV_PY)

def run_in_venv(code_str, timeout=900):
    """Run a snippet in the PySCF environment, from the case folder, and print its output."""
    if not HAVE_VENV:
        print("PySCF environment not found (see ../../case2_chemistry/README.md). Saved results are shown instead.")
        return
    r = subprocess.run([VENV_PY, "-c", textwrap.dedent(code_str)], cwd=CASE, capture_output=True, text=True, timeout=timeout)
    print(r.stdout)
    err = "\n".join(l for l in r.stderr.splitlines() if l.strip() and "Warning" not in l and "warn" not in l)
    if err: print(err[-2000:])

print("PySCF environment available:", HAVE_VENV)
''')

# ---------------------------------------------------------------- 1
md(nb, r'''
## 1 · The conservation problem: bronze disease

Copper and bronze objects from burial or marine sites often carry **chlorides** absorbed from soil or sea water.
Next to the metal, these form **nantokite, CuCl**, a copper(I) chloride. While the object stays buried and short of
oxygen, nothing happens. Once it is excavated and meets **moist air**, a cycle starts (Scott 2000, *Copper and
Bronze in Art*):

$$4\,\mathrm{CuCl} + \mathrm{O_2} + 4\,\mathrm{H_2O} \;\longrightarrow\; 2\,\mathrm{Cu_2(OH)_3Cl} + 2\,\mathrm{HCl}$$
$$2\,\mathrm{HCl} + 2\,\mathrm{Cu} \;\longrightarrow\; 2\,\mathrm{CuCl} + \mathrm{H_2}\quad\text{(the acid attacks fresh metal, making new CuCl)}$$

The product, $\mathrm{Cu_2(OH)_3Cl}$ (atacamite / paratacamite), is a **light-green powder** that takes up more
volume than the metal it replaces. The surface pits, cracks and flakes, and the reaction feeds itself.

Conservators respond by keeping objects dry (below about 40 % relative humidity), by washing out chloride, and by
**inhibitors** such as benzotriazole (BTA), which binds to copper. Questions where computation could help include:

* How strongly does chloride bind to Cu(I) and Cu(II)? Which species are stable?
* What drives the Cu(I) → Cu(II) oxidation step?
* Why do some inhibitors bind copper better than others?

All of these rest on **energies of molecules and surfaces**, which come from quantum chemistry. Copper chemistry is
hard for classical methods: the partly filled Cu 3d shell and charge-transfer states give strong **electron
correlation**. That makes it a fair test case for quantum computing.
''')

# ---------------------------------------------------------------- 2
md(nb, r'''
## 2 · The "data": two molecular models

In chemistry the input is not a table of measurements but a **molecule**: which atoms, where they sit, the total
charge and spin, and a **basis set** (the set of functions used to describe each atom's orbitals).

| model | what it represents | geometry | charge, spin | electrons |
|---|---|---|---|---|
| **CuCl** | the molecular unit of nantokite, the Cu(I) chloride behind the cycle | diatomic; Cu–Cl = 2.05 Å at equilibrium, stretched up to 4.5 Å | neutral, closed shell | 29 + 17 = 46 |
| **[CuCl₄]²⁻** | a Cu(II) chloro-complex, a model of the oxidised copper chloride chemistry | Cu with four Cl at 2.25 Å, flattened tetrahedron (D₂d) | −2, one unpaired electron (doublet) | 29 + 4·17 + 2 = 99 |

These are deliberately **small, gas-phase models**: big enough to show the difficulty, small enough to treat
exactly where possible. Real corrosion happens in solids and at wet surfaces, which is much harder (section 7).

The live cell builds both molecules with PySCF and prints what a calculation starts from.
''')
code(nb, r'''
run_in_venv("""
import numpy as np
from chem_common import cucl, cucl4, mean_field
for name, mol in (("CuCl  (def2-SVP, r = 2.05 A)", cucl(2.05)), ("CuCl4^2- (def2-SVP)", cucl4())):
    print("=" * 70); print(name)
    print("atoms (x, y, z in Angstrom):")
    for a, xyz in zip(mol.elements, mol.atom_coords(unit="Angstrom")):
        print(f"   {a:2s} {xyz[0]:8.3f} {xyz[1]:8.3f} {xyz[2]:8.3f}")
    print(f"electrons = {mol.nelectron},  charge = {mol.charge},  unpaired electrons = {mol.spin}")
    print(f"basis functions (spatial orbitals) = {mol.nao}  ->  spin orbitals = {2*mol.nao}")
    mf = mean_field(mol)
    e = mf.mo_energy; occ = mf.mo_occ
    homo = np.where(occ > 0)[0].max()
    print(f"mean-field (Hartree-Fock) energy = {mf.e_tot:.6f} Hartree")
    print("orbital energies around the Fermi level (Hartree; occupation in brackets):")
    for i in range(max(0, homo - 4), min(len(e), homo + 4)):
        print(f"   orbital {i:3d}: {e[i]:8.4f}  [{occ[i]:.0f}]")
""")
''')
md(nb, r'''
**What the numbers mean.**
* **Electrons and orbitals** set the size of the problem. With the small def2-SVP basis, CuCl already has 49
  spatial orbitals (98 spin orbitals) for 46 electrons. Larger, more accurate basis sets (def2-TZVP, used for the
  big active spaces later) have even more.
* **Hartree–Fock** is the mean-field starting point: each electron feels only the *average* of the others.
* The orbitals just below and above the **Fermi level** (the boundary between occupied and empty orbitals) are the
  ones where correlation matters most. These are mainly Cu 3d / 4s and Cl 3p. They become the **active space**.

Energies are in **Hartree** (Ha). 1 mHa ≈ 2.6 kJ/mol. **Chemical accuracy**, the precision needed to predict
reaction energies usefully, is 1.6 mHa (1 kcal/mol).
''')

# ---------------------------------------------------------------- 3
md(nb, r'''
## 3 · The computational problem

### 3.1 What has to be computed

We want the **ground-state energy** $E_0$ of the electrons for fixed nuclei, the lowest eigenvalue of the
electronic Hamiltonian:

$$H = E_{\text{core}} + \sum_{pq} h_{pq}\, a_p^\dagger a_q + \tfrac12 \sum_{pqrs} g_{pqrs}\, a_p^\dagger a_q^\dagger a_r a_s .$$

The numbers $h_{pq}$ (one-electron integrals) and $g_{pqrs}$ (electron-repulsion integrals) are computed
classically from the molecule. They are the real **input data** of this problem. Energies at several geometries
give bond strengths and reaction energies, the quantities the conservation questions need.

### 3.2 Why it is hard: the determinant explosion

The exact answer, **full configuration interaction (FCI)**, writes the wavefunction as a sum over **determinants**:
every way of placing $N_\alpha$ spin-up and $N_\beta$ spin-down electrons into $N_o$ orbitals. Their number is

$$N_{\det} = \binom{N_o}{N_\alpha}\binom{N_o}{N_\beta},$$

and an exact classical solver must store one number per determinant. The cell shows the growth for half-filled
active spaces (N electrons in N orbitals).
''')
code(nb, r'''
rows = []
for N in (4, 6, 8, 10, 14, 18, 20, 24, 26, 30, 40, 60):
    nd = comb(N, N // 2) ** 2
    rows.append(dict(active_space=f"({N}e, {N}o)", qubits_needed=2 * N, determinants=nd,
                     memory_one_vector=f"{nd * 8 / 1e9:.2g} GB"))
t = pd.DataFrame(rows)
fig, ax = plt.subplots(figsize=(6.5, 3.5))
ax.semilogy([2 * int(s.split("e")[0][1:]) / 2 for s in t.active_space], t.determinants.astype(float), "o-", color="#c0392b")
ax.axhline(9.1e11, color="0.4", ls="--"); ax.text(4, 2e12, "largest exact CI ever done: (24e,24o), 9.1e11 determinants", fontsize=7)
ax.set_xlabel("active orbitals N (with N electrons)"); ax.set_ylabel("determinants"); plt.show()
t["determinants"] = t.determinants.map(lambda v: f"{v:.2e}")
display(t)
''')
md(nb, r'''
* Exact classical solutions stop at about **(24e, 24o)** (Vogiatzis et al. 2017). That calculation handled
  9.1 × 10¹¹ determinants, fewer than the plain formula's 7.3 × 10¹² because symmetry removes many of them.
  A (30e, 30o) space would need about 190 million GB for a single vector.
* The **qubit count** grows only **linearly**: one qubit per spin orbital, so $2N$. A quantum computer stores the
  whole wavefunction in $2N$ qubits. This is the core reason quantum chemistry is the strongest candidate for
  quantum advantage.
''')

# ---------------------------------------------------------------- 4
md(nb, r'''
## 4 · The classical methods (what quantum has to beat)

| method | what it does | cost | role here |
|---|---|---|---|
| **RHF / ROHF** (Hartree–Fock) | mean field, no correlation | cheap | starting point |
| **CCSD(T)** (coupled cluster) | approximates correlation over *all* valence electrons; the "gold standard" for well-behaved molecules | $\sim N^7$, seconds here | strongest practical classical reference |
| **CASCI(n,m)** | *exact* (FCI) inside an active space of n electrons in m orbitals, mean field outside | combinatorial in m | exactly what a quantum computer on 2m qubits would target |
| **CASSCF(n,m)** | CASCI that also optimises the orbitals | a little more | better active space |

A warning sign for coupled cluster is a large **T1 diagnostic** or a big **(T) correction**, both of which suggest
**multireference** character (several determinants matter at once). Then exact active-space methods are needed,
and that is where quantum computing could come in.

### 4.1 Results along the Cu–Cl bond (saved from `classical_refs.py`)

The bond is stretched from 1.85 to 4.5 Å. Stretching a bond is the textbook way to create strong correlation.
''')
code(nb, r'''
ref = pd.read_csv(os.path.join(RES, "classical_refs.csv"))
piv = ref.pivot_table(index="r", columns="method", values="energy")
sec = ref.pivot_table(index="r", columns="method", values="seconds")
fig, axes = plt.subplots(1, 2, figsize=(12, 3.8))
for m, st in (("RHF", "k--"), ("CCSD", "d-"), ("CCSD(T)", "-"), ("CASSCF(10,10)", "^-")):
    axes[0].plot(piv.index, piv[m], st, label=m)
axes[0].set_xlabel("Cu–Cl distance (Å)"); axes[0].set_ylabel("total energy (Ha)"); axes[0].legend(fontsize=8, frameon=False)
axes[0].set_title("Potential-energy curves", fontsize=9)
rel = piv.sub(piv["CCSD(T)"], axis=0) * 1000
for m, st in (("CASCI(4,4)", "o-"), ("CASCI(6,6)", "s-"), ("CASCI(10,10)", "v-"), ("CASSCF(10,10)", "^-"), ("CCSD", "d-")):
    axes[1].plot(rel.index, rel[m], st, label=m)
axes[1].axhline(0, color="#2a7f62", lw=2, label="CCSD(T)")
axes[1].set_xlabel("Cu–Cl distance (Å)"); axes[1].set_ylabel("energy above CCSD(T) (mHa)")
axes[1].set_title("How far each method sits above CCSD(T)", fontsize=9); axes[1].legend(fontsize=7, frameon=False, ncol=2)
plt.tight_layout(); plt.show()
corr = (piv["RHF"] - piv["CCSD(T)"]) * 1000
cas = (piv["RHF"] - piv["CASCI(6,6)"]) * 1000
display(pd.DataFrame({"correlation energy, CCSD(T) (mHa)": corr.round(0), "captured by CASCI(6,6) (mHa)": cas.round(1),
                      "(T) correction (mHa)": ((piv["CCSD"] - piv["CCSD(T)"]) * 1000).round(1),
                      "CCSD(T) time (s)": sec["CCSD(T)"].round(2), "CASCI(6,6) time (s)": sec["CASCI(6,6)"].round(3)}))
''')
md(nb, r'''
**What this shows.**
* Correlation is **large**: CCSD(T) lowers the energy by about 400 mHa compared with Hartree–Fock, and it takes
  **under a second**.
* The small active spaces that near-term quantum computers could handle (8–12 qubits) capture only **2–5 mHa**
  near equilibrium (23 mHa at 4.5 Å), a sliver of the correlation. They sit hundreds of mHa *above* CCSD(T).
* The (T) correction grows as the bond stretches, the sign of multireference character. That stretched,
  multireference region is where exact active-space methods (and therefore quantum computers) are needed, but it
  needs **large** active spaces.
''')

# ---------------------------------------------------------------- 5
md(nb, r'''
## 5 · The role of quantum computing

A quantum computer would take over exactly **one step**: finding the lowest eigenvalue of the active-space
Hamiltonian.

```
 molecule ──► Hartree–Fock ──► choose active space ──► integrals h, g ──► [ GROUND-STATE ENERGY ] ──► reaction
 (atoms,       (classical)        (classical)            (classical)        ▲ quantum would do this       energies,
  geometry)                                                                                               interpretation
```

### 5.1 Step A: turn orbitals into qubits (Jordan–Wigner)

Each **spin orbital** becomes one qubit: $|1\rangle$ = occupied, $|0\rangle$ = empty. A determinant is simply a
bitstring, and the wavefunction is a superposition of bitstrings. The creation and annihilation operators become
strings of Pauli matrices, so $H$ becomes a weighted sum of **Pauli strings** such as $0.12\,Z_0Z_1$ or
$0.03\,X_0X_1Y_2Y_3$.

The live cell builds the qubit Hamiltonian for CuCl in a (4e, 4o) active space (8 qubits), prints some of its
terms, and checks the translation. Its lowest eigenvalue, among states with the right number of electrons, must
equal PySCF's exact CASCI energy.
''')
code(nb, r'''
run_in_venv("""
import numpy as np
from chem_common import cucl, mean_field, active_integrals, to_pennylane, casci_energy, sector_ground_energy
mf = mean_field(cucl(2.05))
ecore, h1, eri, _ = active_integrals(mf, 4, 4)
print(f"active space (4e, 4o): core energy = {ecore:.4f} Ha;  h has {h1.size} numbers, g has {eri.size}")
H, _ = to_pennylane(ecore, h1, eri)
coeffs, ops = H.terms()
print(f"qubit Hamiltonian on 8 qubits: {len(ops)} Pauli strings")
idx = np.argsort(-np.abs(coeffs))
print("largest terms:")
for i in idx[:8]:
    print(f"   {coeffs[i]:+12.5f}  x  {ops[i]}")
e_q = sector_ground_energy(H, 8, 4)
e_c = casci_energy(mf, 4, 4)
print(f"lowest eigenvalue of qubit H (4 electrons): {e_q:.10f} Ha")
print(f"PySCF CASCI(4,4) energy:                   {e_c:.10f} Ha")
print(f"difference: {abs(e_q - e_c):.1e} Ha  -> translation is exact")
""")
''')
md(nb, r'''
The constant term (the identity) carries the core energy, about −2098 Ha. The chemistry lives in the small
coefficients. A quantum computer must **measure** these terms, and their total size (the **1-norm λ**) sets how
many measurements are needed.

### 5.2 Step B, near-term: VQE (variational quantum eigensolver)

```
       ┌──────────── classical optimiser adjusts θ ◄───────────┐
       ▼                                                       │
 prepare |ψ(θ)⟩ on the quantum chip ──► measure each Pauli term many times ──► E(θ) = Σ c_k ⟨P_k⟩
```

* The **ansatz** $|\psi(\theta)\rangle$ here is Hartree–Fock plus all single and double excitations (a UCCSD-type
  circuit, PennyLane's `AllSinglesDoubles`).
* VQE is a **heuristic**. It can at best reach the exact CASCI energy of its active space, never beyond it.
* On a real chip each $E(\theta)$ is estimated from **shots**, and noise adds bias.

The live cell runs a noiseless, simulated 8-qubit VQE for CuCl and prints the energy at each optimiser step.
''')
code(nb, r'''
run_in_venv("""
import time, numpy as np, pennylane as qml
from pennylane import numpy as pnp
from scipy.optimize import minimize
from chem_common import cucl, mean_field, active_integrals, to_pennylane, casci_energy
mf = mean_field(cucl(2.05)); ecore, h1, eri, _ = active_integrals(mf, 4, 4); H, _ = to_pennylane(ecore, h1, eri)
t = time.perf_counter(); e_exact = casci_energy(mf, 4, 4); t_exact = time.perf_counter() - t
hf = qml.qchem.hf_state(4, 8); s, d = qml.qchem.excitations(4, 8)
print(f"Hartree-Fock bitstring (occupied spin orbitals = 1): {''.join(map(str, hf))}")
print(f"single excitations: {len(s)}, double excitations: {len(d)} -> {len(s)+len(d)} parameters")
dev = qml.device('lightning.qubit', wires=8)
@qml.qnode(dev, diff_method='adjoint')
def E(p):
    qml.AllSinglesDoubles(p, wires=range(8), hf_state=hf, singles=s, doubles=d)
    return qml.expval(H)
hist = []
f = lambda x: (hist.append(float(E(pnp.array(x)))), hist[-1])[1]
g = lambda x: np.asarray(qml.grad(E)(pnp.array(x, requires_grad=True)), float)
t = time.perf_counter(); minimize(f, np.zeros(len(s) + len(d)), jac=g, method='L-BFGS-B'); t_vqe = time.perf_counter() - t
for i, e in enumerate(hist): print(f'  step {i}: E = {e:.8f} Ha   (error vs exact CASCI {1e3*(e-e_exact):+.4f} mHa)')
print(f'VQE (simulated) {t_vqe:.2f} s   vs   exact CASCI {t_exact*1000:.1f} ms on a laptop')
""")
''')
md(nb, r'''
### 5.3 Step B, fault-tolerant: quantum phase estimation (QPE)

QPE prepares a starting state close to the ground state (for example Hartree–Fock), applies the time evolution
$e^{-iHt}$ (or a "qubitised" walk) controlled by extra qubits, and reads the energy off as a phase, to a precision
fixed in advance. Its cost grows **polynomially** with the number of orbitals, while exact classical CI grows
**combinatorially**. That is a real separation, but it needs error-corrected qubits.

To keep the number of gates down, the Hamiltonian is compressed by **double factorisation** (von Burg et al. 2021):
the electron-repulsion tensor $g$ is split into a short list of low-rank pieces. PennyLane's resource estimator
(`qml.estimator.DoubleFactorization`) then counts logical qubits and Toffoli gates for chemical accuracy.
''')

# ---------------------------------------------------------------- 6
md(nb, r'''
## 6 · The benchmark design

| question | quantum side | classical side | measure |
|---|---|---|---|
| **A. Today**: does VQE add anything? | noiseless simulated VQE, 8 and 12 qubits, 3 bond lengths | exact CASCI in the same active space; CCSD(T) over all electrons | error, run time, shots and gates a chip would need |
| **B. Future**: what would QPE cost where exact CI fails? | QPE with double factorisation, chemical accuracy | the exact-CI limit, about (24e,24o) | logical qubits, Toffolis, wall time at 1/10/100 µs per Toffoli, physical qubits |

For B, the active spaces are CuCl in def2-TZVP, from (10e,10o) up to (30e,60o), and [CuCl₄]²⁻ in def2-SVP, from
(13e,9o) up to (33e,50o). The surface-code assumptions are the same as in Case 1 ($p = 10^{-3}$, 1 % failure
budget, $2d^2$ physical qubits per logical qubit, factories not counted).

The comparison is generous to quantum in two ways:
* VQE is run **noiselessly**.
* QPE is compared with **exact** classical CI, not with the approximate methods (CCSD(T), DMRG) chemists actually
  use.
''')

# ---------------------------------------------------------------- 7
md(nb, r'''
## 7 · Results

### 7.1 VQE (question A)
''')
code(nb, r'''
v = pd.read_csv(os.path.join(RES, "vqe.csv"))
show = v[["r", "cas", "qubits", "parameters", "err_mHa", "vqe_sim_s", "casci_s", "pauli_terms", "one_norm",
          "shots_chem_acc_naive", "two_qubit_gates", "hf_err_mHa"]].copy()
show["shots_chem_acc_naive"] = show.shots_chem_acc_naive.map(lambda x: f"{x:.1e}")
display(show.rename(columns={"r": "Cu–Cl (Å)", "cas": "active space", "err_mHa": "VQE error (mHa)",
                             "vqe_sim_s": "VQE sim (s)", "casci_s": "exact CASCI (s)", "one_norm": "1-norm λ",
                             "shots_chem_acc_naive": "shots per energy", "hf_err_mHa": "correlation in CAS (mHa)"}).round(4))
''')
md(nb, r'''
* VQE reaches the exact active-space energy in all six runs (error ≤ 0.052 mHa, far inside chemical accuracy).
* But exact CASCI gets the **same number in 7–160 ms** on a laptop.
* On hardware, each energy needs about $(\lambda/\varepsilon)^2$ ≈ **5–36 million shots** (with ε = 1.6 mHa), and the
  circuits have **268–1,422 two-qubit gates**, too deep for today's error rates. A full optimisation needs that for
  every step.
* The "correlation in CAS" column shows how little of the chemistry these spaces hold: 0.04–23 mHa, against about
  410–460 mHa in total.

### 7.2 QPE (question B)
''')
code(nb, r'''
q = pd.read_csv(os.path.join(RES, "resource_estimate.csv"))
q = q[q.determinants > 100]          # drop the trivial (33e,17o) space, which is almost full
def days(d): return f"{d*1440:.0f} min" if d < 1/24 else (f"{d*24:.1f} h" if d < 1 else f"{d:.1f} d")
tbl = pd.DataFrame({
    "system": q.system, "active space": [f"({e}e,{o}o)" for e, o in zip(q.n_electrons, q.n_orbitals)],
    "determinants": q.determinants.map(lambda x: f"{x:.1e}"),
    "exact CI possible?": q.beyond_exact_classical.map({True: "no", False: "yes"}),
    "logical qubits": q.logical_qubits, "Toffolis": q.toffoli.map(lambda x: f"{x:.1e}"),
    "QPE @1µs": q.qpe_days_tau1us.map(days), "QPE @10µs": q.qpe_days_tau10us.map(days), "QPE @100µs": q.qpe_days_tau100us.map(days),
    "physical qubits (10µs)": q.physical_qubits_data_10us.map(lambda x: f"{x/1e6:.1f} M")})
display(tbl.reset_index(drop=True))
display(Image(os.path.join(RES, "fig_case2.png"), width=900))
''')
md(nb, r'''
* Where exact CI is **still possible** (top rows), QPE would take minutes to a few hours on a machine that does not
  exist yet, while a classical computer already solves these spaces exactly. QPE is not needed there.
* **Beyond the exact-CI limit**, QPE needs **1,400–5,100 logical qubits** and **10⁹–10¹⁰ Toffolis**: about
  **4 hours to 4.5 days per energy** at 10 µs per Toffoli, on **2–11 million physical qubits**.
* This is the only place in the whole audit where a quantum algorithm has a better-than-quadratic edge, but only
  **over exact classical methods**. That is not enough for the verdict rule, which judges C1 and C2 against the best
  classical method in use, approximate methods included.

### 7.3 Why the verdict is "not useful on current evidence"

1. **Approximate classical methods compete, and we did not show that they fail.** CCSD(T) recovered the dynamic
   correlation here in under a second; DMRG and selected CI routinely treat active spaces of 30–60 orbitals. We did
   not run them on these systems. Lee et al. (2023) found no evidence of a *generic* exponential quantum advantage
   for ground-state chemistry. C1 and C2 are therefore rated N, not F, and the pairing does not pass the gates.
2. **QPE needs a good starting state** (one with large overlap with the true ground state). That is not guaranteed
   for strongly correlated systems.
3. **Real corrosion happens on surfaces and in solids.** Periodic models cost 2,292–38,598 logical qubits and about
   10¹³–10¹⁶ T gates (Nguyen et al. 2026, rapid-review item A1).
4. **The archaeological payoff is indirect.** Better Cu–Cl energies could explain corrosion and guide inhibitor
   design. But conservation practice (dry storage, washing, BTA) rests on experiment, and it would not change
   because of one more accurate energy.
''')

# ---------------------------------------------------------------- 8
md(nb, r'''
## 8 · Verdict against the usefulness criteria

| criterion | VQE (near-term) | QPE (fault-tolerant) |
|---|---|---|
| **C1** classical difficulty | U: exact CASCI < 0.2 s | N: exact CI infeasible beyond ~24 orbitals, but approximate methods (DMRG, selected CI, CCSD(T)) not shown to fail |
| **C2** type of speed-up | U: heuristic, capped by the active space | N: polynomial vs combinatorial only against exact methods; no shown separation from approximate methods (Lee et al. 2023) |
| **C3** resources | U: 5–36 M shots per energy, 268–1,422 two-qubit gates | N: 1.4k–5.1k logical qubits, hours to days, 2–11 M physical qubits |
| **C4** input / output | N: classical Hamiltonian in, many shots out | F: a small classical Hamiltonian in, one energy out |
| **C5** archaeological payoff | N: small spaces miss most of the chemistry | N: indirect, via corrosion and inhibitor chemistry |

These ratings are rows R8 and R9 of the usefulness matrix (`../../usefulness_matrix/matrix.csv`).

**Conclusion.** Near-term VQE is **not useful**. Fault-tolerant QPE is **not useful on current evidence**, but it is
one of the two pairings in the audit that **come closest** (the other is QPE for surfaces and solids, row R10). It
would become conditionally useful, in the long term, only if DMRG, selected CI and similar approximate methods were
shown to fail for these copper-chloride systems; neither this case study nor the literature we found shows that. Its
value would lie in the *chemistry* behind conservation, not in archaeological inference itself.

**Limits of this case.**
* Gas-phase molecular models only.
* The VQE is noiseless.
* The resource estimates use one factorisation method (double factorisation; tensor hypercontraction can be
  cheaper).
* The determinant counts assume half filling.

### Glossary
* **Active space (n e, m o)**: the n electrons in m orbitals treated exactly; the rest at mean-field level.
* **Determinant**: one way of placing the electrons in the orbitals (one bitstring).
* **Correlation energy**: the energy missing from mean-field theory.
* **Chemical accuracy**: 1.6 mHa (1 kcal/mol).
* **Jordan–Wigner**: the mapping from occupied/empty spin orbitals to qubit states $|1\rangle/|0\rangle$.
* **VQE**: variational quantum eigensolver (near-term, heuristic).
* **QPE**: quantum phase estimation (fault-tolerant, precise).
* **Toffoli**: the costly gate in error-corrected machines.

Full technical write-up: `../../case2_chemistry/README.md`.
''')
nbf.write(nb, sys.argv[1])
