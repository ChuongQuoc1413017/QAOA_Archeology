# Peer Review Report — Peer Reviewer 3 (Cross-disciplinary: conservation chemistry)

## Manuscript Information
- **Title**: How useful are quantum algorithms for archaeology? A usefulness audit with three case studies
- **Review Date**: 2026-12-02
- **Review Round**: Round 1

## Reviewer Information
- **Role**: Peer Reviewer 3 (Perspective)
- **Identity**: Conservation scientist and computational chemist working on copper-alloy corrosion (nantokite, copper hydroxychlorides, benzotriazole inhibition), experienced with CCSD(T), CASSCF and DMRG for transition-metal chlorides.
- **Review Focus**: Adequacy of the molecular models for bronze disease, active-space choices and approximate classical competitors, and whether better energies would change conservation decisions.

## Overall Assessment
- **Recommendation**: Major Revision
- **Confidence**: 4 — core expertise in corrosion chemistry and electronic structure; QPE costing adjacent.

### Summary Assessment
Case 2 asks whether quantum simulation could help with bronze disease, using CuCl along its bond coordinate and [CuCl₄]²⁻ as models, with CCSD(T) and CASCI references, small-space VQE and double-factorised QPE estimates. The near-term conclusion (VQE adds nothing) is well supported and clearly argued. The paper is also admirably frank, in §5.3, that the conservation questions concern surfaces and solids in water and are answered today by experiment. My concerns are with the chemistry behind the one positive verdict. Gas-phase CuCl dissociation is not a step in bronze disease, so the stretched-bond regime used to motivate multireference treatment does not match the chemistry named. The [CuCl₄]²⁻ complex is a reasonable fragment, but there is no description of active-space selection, geometry, spin state or basis set. The comparison with "the largest exact calculation" overstates classical difficulty, since DMRG routinely treats Cu active spaces of 30–50 orbitals. These points do not affect the negative verdicts but they do bear on the positive one, so I recommend major revision.

## Strengths

### S1: Near-term verdict is well supported
VQE reproduces CASCI to within 0.052 mHa, but CASCI gives the same answers in fractions of a second, and the active spaces capture only a small part of the correlation energy.
**Evidence Anchor**: `text: §4.3 "The small active spaces a near-term device could treat (8--12 qubits) captured only 0.04--23 mHa of it."`

### S2: Honest statement of indirect payoff
The paper concedes that better energies would inform mechanism, not conservation practice.
**Evidence Anchor**: `text: §5.3 "Both are also answered today by experiment: humidity-controlled storage trials and electrochemical testing of inhibitors"`

## Weaknesses

### W1: The stretched CuCl bond is not part of bronze-disease chemistry
**Problem**: The multireference motivation rests on the growth of the (T) correction at the stretched CuCl bond, but bronze disease involves solid nantokite reacting with water and oxygen, not gas-phase Cu–Cl dissociation.
**Evidence Anchor**: `text: §4.3 "Single-reference methods begin to struggle at the stretched bond: the (T) correction grows from 14 mHa at equilibrium to 51 mHa at 4.5 \AA{}."`
**Why it matters**: The C1 = F rating for chemistry is partly justified by this regime; if the relevant species are near equilibrium, single-reference methods may be adequate.
**Suggestion**: Either replace the bond-stretch scan with chemically relevant steps (e.g. CuCl hydration, oxidation of Cu(I) to Cu(II), Cl⁻ release, cluster models of nantokite surfaces) or state clearly that the scan is a generic stress test of multireference character and not bronze-disease chemistry.
**Severity**: Major
**Confidence**: 5 — core expertise

### W2: Computational details for Case 2 are missing
**Problem**: Basis set, geometries, spin states, active-space selection (which orbitals, how chosen) and the treatment of the [CuCl₄]²⁻ charge are not stated in the main text.
**Evidence Anchor**: `absence: §3.3 — expected basis set, geometry source, spin state and active-space selection procedure; checked §3.3, §4.3, Fig. 1 caption`
**Why it matters**: The resource estimates (logical qubits, Toffoli counts) and the correlation-energy fractions depend directly on these choices; chemists cannot assess or reproduce the numbers.
**Suggestion**: Add a short paragraph or a table: basis, geometry source, multiplicity, active-space selection method (e.g. AVAS or natural-orbital occupation thresholds) for each of the 8–60-orbital spaces.
**Severity**: Major
**Confidence**: 5 — core expertise

### W3: DMRG and selected CI not quantified for these active spaces
**Problem**: The paper names DMRG and selected CI as strong competitors but gives no estimate of their cost or accuracy for 30–60-orbital Cu–Cl active spaces, where DMRG with moderate bond dimension is commonly used.
**Evidence Anchor**: `text: §4.3 "Approximate classical methods such as CCSD(T), DMRG and selected configuration interaction remain strong competitors"`
**Why it matters**: Without this, the reader cannot tell whether QPE at 4 h–4 days per energy would deliver anything DMRG does not already deliver in hours on a cluster.
**Suggestion**: Cite published DMRG/selected-CI results for comparable copper or transition-metal chloride active spaces and state the expected cost; if feasible, run a DMRG calculation on one 30-orbital space.
**Severity**: Major
**Confidence**: 4 — core expertise in methods; specific benchmark literature to be checked

### W4: Pigment chemistry is claimed in the verdict but not studied
**Problem**: The matrix row and conclusion extend the conditional verdict to "corrosion or pigment chemistry", but no pigment system is modelled.
**Evidence Anchor**: `text: §6 "One credible long-term case remains: fault-tolerant simulation of correlated corrosion and pigment chemistry."`
**Why it matters**: Pigments (e.g. copper-based blues and greens, lead pigments) have different electronic-structure character; the generalisation is not supported by the case study.
**Suggestion**: Restrict the verdict to copper-chloride corrosion chemistry, or add literature evidence for pigment systems and mark that row as rated from the literature.
**Severity**: Minor
**Confidence**: 4 — core expertise

## Detailed Comments
- **§3.3**: The description of bronze disease is accurate; consider citing a more recent conservation review alongside Scott (2000, 2002).
- **§5.3**: The two conservation questions are well chosen. Relative stability at museum humidity is a thermodynamic question that also needs entropic and solvation terms, which electronic energies alone do not give; say so.
- **Fig. 1b**: The non-monotonic determinant count for [CuCl₄]²⁻ at 17 orbitals (fewer determinants than at 13) needs an explanation in the caption or text (electron count per active space).

## Questions for Authors
1. Which chemical step in bronze disease do you expect to be strongly correlated near equilibrium geometry?
2. How were the 20–60-orbital active spaces selected, and how many electrons are in each?
3. Would you restrict the positive verdict to copper-chloride corrosion models?

## Minor Issues
- §3.3: "standing in for copper(II) chloride species" — state the geometry (D2d vs square planar) used.
- §4.3: give units consistently (Ha vs mHa).

## Criterion-Bound Judgements
Calibration status: `NOT_CALIBRATED`

| Dimension | Judgement | Evidence anchor(s) | Rationale | Decision bearing? |
|---|---|---|---|---|
| Methodological Rigor | PARTLY_MEETS | §3.3 | Missing computational details | Yes (W2) |
| Evidence Sufficiency | PARTLY_MEETS | §4.3 | Model relevance and competitor costs unclear | Yes (W1, W3) |
| Argument Coherence | PARTLY_MEETS | §6 | Verdict generalised to pigments | No |
| Significance & Impact | PARTLY_MEETS | §5.3 | Honest about indirect payoff | No |
| Literature Integration | PARTLY_MEETS | §3.3, §4.3 | DMRG/SCI literature not used | No |
| Originality | NOT_ASSESSED | — | Outside focus | — |
| Writing Quality | MEETS | — | Clear | No |
