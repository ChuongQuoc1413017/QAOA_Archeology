# Appraisal of the nine included studies on six criteria (Online Resource 1)

Added in revision (2026-12-02). One reviewer, AI-assisted, as for the screening. Sources: full texts for D2, D3, D4
and D6 (`fulltext_appraisal.md`); abstracts or metadata for the others (`rapid_review.md`).

Key: **Y** = met; **P** = partly met; **N** = not met; **NR** = not reported or not assessable from what could be read;
**NA** = not applicable.

| Criterion | Question |
|---|---|
| Baseline | Is there a strong classical baseline (best-known classical method, or exact optimum for optimisation)? |
| Design | Are classical and quantum models tuned with the same budget, without tuning on the test set? |
| Statistics | Are uncertainty (several seeds or folds) and a significance test reported? |
| Hardware | Is there a hardware or noise-model run, or a resource estimate for scale? |
| Code/data | Are code and data public? |
| Archaeological validity | Is the result checked against archaeological evidence or its interpretive meaning discussed? |

| Study | Read | Baseline | Design | Statistics | Hardware | Code/data | Archaeological validity |
|---|---|---|---|---|---|---|---|
| D1 Guingo et al. 2026 (artefact images, QNN) | metadata | NR | NR | NR | NR | NR | NR |
| D2 Kayıkcı et al. 2026 (vessel class, QSVC) | full text | Y | P (QSVC settings not stated) | P (repeated CV for classical models only) | N (noiseless simulator) | N | P (class imbalance not addressed) |
| D3 Alviz-Meza et al. 2026 (lead isotopes, fidelity kernel) | full text | Y (tuned RBF kernel) | P | N (no variance reported) | N (statevector) | P (data only) | Y (compared with known isotopic provinces) |
| D4 Fan et al. 2026 (heritage images, hybrid QNN) | full text | P (baselines not size-matched) | N | N (single split, no variance) | N (noise test reports fidelity only) | N (on request) | N |
| D5 Chiatto et al. 2025 (visitor routing, QAOA) | abstract | N | NR | NR | N (simplified simulation) | NR | NA (logistics) |
| D6 Wang & Ha 2026 (tourism matching, QAOA + quantum walk) | full text | Y (exact MILP) | Y (same tuning pilot, equal time caps) | Y (20 seeds) | N (MPS simulator) | NR | NA (logistics) |
| D7 Yu 2023 (relic material simulation) | abstract | N (conceptual) | NA | NA | N | NR | N |
| D8 Isea 2026 (Aramaic polysemy, QNLP) | abstract | N | NR | NR | NR | NR | NR |
| D9 Goshu & Ridwan 2026 (Ge'ez texts, hybrid QML) | abstract | P (baselines named, no results) | NR | NR | NR | NR | NR |

Summary: no study meets all six criteria. The most complete (D6) meets three, and its exact classical solver beats the
quantum hybrid. Five of the nine could be assessed only from abstracts or metadata.
