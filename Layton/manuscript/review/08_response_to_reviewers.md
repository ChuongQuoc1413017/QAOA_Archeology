# Response to Reviewers (Round 1)

**Manuscript:** How useful are quantum algorithms for archaeology? A usefulness audit with three case studies
**Target journal:** Journal of Archaeological Method and Theory
**Date:** 2026-12-02

We thank the reviewers. Below, each item from the editorial decision is answered with the change made and where it is, or the reason it was not made. Section numbers refer to the revised manuscript.

**Items the author must complete before submission are marked ⚠.**

## Required revisions

**R1. Chemistry verdict inconsistent with the rating rule** (DA-1, R1-W3, R3-W3).
We agree. We chose to apply the rule as written. C1 and C2 for both chemistry pairings are now rated N, because no advantage over approximate classical methods (DMRG, selected CI) has been shown, and the verdicts are now "not useful on current evidence". The two pairings are reported as the closest candidates, which would become conditionally useful if approximate methods were shown to fail. §2.2 now states that C1 and C2 are judged against approximate methods as well as exact ones. Changed: abstract; §1 (answer in brief); §2.2; §4.3 (last paragraph, with Chan & Sharma 2011 on DMRG); §5.1 (new first two paragraphs and robustness count); §5.2 (last paragraph); §5.4; §6; Fig. 2 and its caption; `usefulness_matrix/matrix.py` and README.

**R2. CuCl bond-stretch scan is not bronze-disease chemistry** (R3-W1).
§3.3 now states that the scan is not a step in bronze disease and is used only as a generic test of multireference character; §4.3 repeats this where the (T) correction is discussed.

**R3. Seriation accuracy on all six referenced datasets; how references were built** (R2-W1, R2-W2, DA-4).
New Table 3 gives |τ_b| for CA, spectral seriation, optimal leaf ordering, the three optima and Q-LNS on all six datasets. §3.2 now names the reference for each dataset with its source and states that the Zuni reference (mean ceramic dates computed from the same counts) and the Bornholm reference (typological sub-periods) are not independent of the data. §4.2 is rewritten: a better optimum does not consistently give a better chronology (better on Nelson, worse on Zuni, equal elsewhere), the Zuni results are flagged as favouring CA, and the C5 argument now rests on the point that a quantum solver can at best return the exact optimum that classical solvers already find. The subset experiment is still on Zuni only, with the caveat stated. Dataset sources are now cited (Lacroix 1997; Racinet 2002; Crema et al. 2016; Ørsnes 1966; Nielsen 1988; Lipo et al. 2015; McClellan 1979; Frerebeau 2025).

**R4. Case 3 confidence intervals and equivalence framing** (R1-W1).
§3.4 now defines the primary comparison (quantum kernel vs RBF-SVM, Holm-corrected over the three tasks) and a smallest difference of interest of 0.05 balanced accuracy. §4.4 reports 95% intervals: the data exclude a quantum gain ≥ 0.05 on pottery and TRB form; on glass the upper bound reaches 0.05; with the extended bandwidth grid a TRB gain of up to about 0.11 cannot be excluded. After Holm correction no primary difference is significant (the earlier TRB p = 0.048 becomes 0.14). The text now says the quantum-kernel verdict rests on cost and type of speed-up, not on accuracy alone. New script: `case3_qml/equivalence.py` → `results/equivalence.csv`.

**R5. Case 2 computational details** (R3-W2).
§3.3 now gives spin states, the [CuCl₄]²⁻ geometry (D2d, Cu–Cl 2.25 Å, 30° flattening), basis sets (def2-TZVP for CuCl estimates; def2-SVP otherwise), the active-space construction (canonical HF orbitals around the Fermi level) and the electron/orbital counts. §3.3 also states the QPE target precision (1.6 mHa). The Fig. 1 caption explains the determinant dip at 17 orbitals.

**R6. Scope of the conclusions; "milliseconds"** (DA-3, DA-7, EIC-W2).
The abstract and §6 now limit the conclusion to the tasks examined, and §6 names unexamined problem classes (spatial analysis, agent-based simulation, artefact phylogenetics, large image and remote-sensing archives); §5.4 lists them as a limitation. "Milliseconds" is corrected to "seconds" in §6 and to "milliseconds to seconds" in §5.1.

**R7. Screening counts and a check on AI-assisted screening** (R1-W6).
§4.1 now gives exact counts from the search logs: 420 records, 380 after deduplication, 357 excluded at title, 23 records (21 works) screened at abstract. §3.1 describes the AI-assisted screening and a manual re-screen of a random 20% sample of title-excluded records (71 of 357).
The re-screen is done: decisions and notes are in `Layton/lit_scan/rescreen_sample.csv` (random seed 20261202). Three of the 71 would have gone on to abstract screening. None is a direct application. One (Santosa et al. 2024, quantum-kernel regression of corrosion-inhibitor efficiency) would have been kept as adjacent evidence and is now cited. §3.1 reports this, and §5.4 states that the check itself was AI-assisted.
⚠ This answers the reviewer only partly, because the check was not done by a human. Before submission, read the 71 decisions in the CSV yourself; it takes about 15 minutes. If you agree, you may describe the check as author-verified.

## Suggested revisions

| Ref | Response |
|---|---|
| S1 Positioning; cite baselines | Done. §1 adds a sentence on the history of seriation-method evaluation (O'Brien & Lyman 1999; Hahsler et al. 2008; Lipo et al. 2015). §3.2 cites spectral seriation (Atkins et al. 1998), optimal leaf ordering (Bar-Joseph et al. 2001) and Hubert's criterion (Hubert et al. 2001). |
| S2 Lists to prose | Done for the introduction, background, Case 1–3 methods, all of §4, §5.1, §5.2 and §5.4. Lists remain only for the verdict rule, the two conservation questions, Box 1 and the declarations. |
| S3 Move secondary numbers to supplement | Partly. The flowchart questions are no longer repeated as a list. Shot and gate counts are kept, because Results now argues from them in prose. |
| S4 Primary comparison with Holm correction | Done (see R4). |
| S5 Simulator time | Done. §4.2 reports 6,656 circuit executions for Q-LNS on Zuni and a hardware lower bound of about 7 s; the 58 s is identified as simulation time. |
| S6 Noise-model configuration | Done. §3.2 states XY-mixer QAOA, p = 1, angles trained without noise, highest transpiler optimisation, no error mitigation. §4.2 adds the n = 3 results, and §5.4 lists the lack of mitigation as a limitation. |
| S7 Extrapolation fits | Done. §3.2 states the work functions and how the constants were fitted; §4.2 states that a tenfold error in the constants moves the crossover by one or two units. |
| S8 C5 reason per row; Bayesian chronology | Done. Bayesian chronology C5 is now U, consistent with §5.2. Per-row reasons remain in Online Resource 5 (`matrix.csv`). |
| S9 Independent rating of the matrix | ⚠ **Not done; needs a second human rater.** We recommend asking one archaeologist and one quantum scientist to rate the ten rows blind to the verdicts and reporting agreement in §5.1. Until then, the robustness count in §5.1 is the only check. |
| S10 Funders, agencies, conservators | Done (§5.3, after Box 1). |
| S11 Restrict chemistry to copper chloride | Done. The chemistry rows are now "Cu–Cl corrosion molecules", and pigments are no longer claimed. |
| S12 Flowchart Q5 | Done. §5.3 states that Q5 is not a gate. |
| S13 C1 near-definitional; growing problem sizes | Done (§5.3, C1 paragraph). |

## Other changes
- Figures 1–3 were regenerated. Fig. 2 shows the new ratings and marks the two closest pairings.
- 13 new references were added. ⚠ **Check them against the originals before submission**, especially Racinet (2002), Nielsen (1988), Ørsnes (1966) and McClellan (1979). Their details come from the archdata and folio package documentation and have no DOI here.
- The abstract is 245 words (JAMT limit 150–250).

## Not changed in this round (affects the Online Resources)
- The executable notebooks (`notebooks/`, Online Resources 2–5) still state the old chemistry verdict. ⚠ Regenerate them before you upload the supplement.
