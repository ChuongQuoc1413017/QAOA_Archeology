# QAOA_Archeology: quantum algorithms for archaeology

This repository has two parts.

| Part | Folder | Question |
| --- | --- | --- |
| **1. Seriation benchmark** (`qseriate`) | `qseriate/`, `experiments/`, `results/`, `figures/`, `tests/` | Can quantum optimisation (QUBO annealing, QAOA, hybrid search) order archaeological assemblages in time? Experiments E1–E14 on nine published datasets. |
| **2. Usefulness audit** (*Layton*) | [`Layton/`](Layton/README.md) | More broadly: for which archaeological problems could quantum algorithms ever beat the best classical methods, and would a better answer change the archaeology? It contains a rapid review, three case studies (seriation, bronze-disease chemistry, classification of finds), a usefulness matrix, notebooks and a manuscript prepared for the *Journal of Archaeological Method and Theory*. |

Part 2 reuses Part 1 as its seriation case study. **Short answer from Part 2:** no near-term quantum approach is
useful for the archaeological problems studied. Only fault-tolerant quantum simulation of corrosion chemistry is a
plausible long-term case, and its payoff to archaeology is indirect. See
[`Layton/README.md`](Layton/README.md).

---

## Part 1 · qseriate: archaeological seriation as quantum optimisation

Code and data pipeline for *Quantum optimisation for archaeological seriation: a general method and a
multi-continent benchmark*. It takes any assemblage × type table (counts or presence/absence) and
returns a relative chronology, with classical, annealing, gate-based QAOA and hybrid solvers side by side.

### Reproduce everything

```bash
pip install -r requirements.txt
python -m pytest -q tests             # 57 tests, ~10 s (includes subspace == PennyLane circuit check)
cd experiments
python e1_benchmarks.py               # all methods x 9 datasets, bootstrap, dissimilarity sensitivity
python e3_qaoa.py                     # XY-QAOA on full datasets (n=5-10), scaling, X vs XY at n=4
python e4_noise.py                    # gate-level noise at n=4 + error-budget model (needs e3)
python e5_large.py                    # hybrid Q-LNS on 16-77 assemblages
python e2_zuni_instances.py           # 200 Zuni sub-problems, significance tests
python e6_fair_qlns.py                # cost-fair Q-LNS: transferred angles vs classical controls (~4 min)
python e7_baselines.py                # stronger baselines: classical window heuristics, Grover mixer, SA on orderings (~4 min)
python e8_landscape.py                # landscape statistics (autocorrelation, local minima, FDC) vs QAOA gain (~10 s)
python e9_hardware.py                 # XY-QAOA compiled for IBM Fez, sampled on its calibrated noise model (~20 min)
# python e9_hardware.py --ibm ibm_fez   # same circuits on real IBM hardware (your own saved IBM Quantum account)
python e10_mixer_design.py            # full vs adjacent swap mixer, uniform vs single-ordering start (~20 min)
python e11_stability.py               # X vs XY over 18 random subsets; 20 training restarts per dataset (~1.5 h)
python e12_tts_penalty.py             # classical time-to-solution (SA, tabu, PT) and penalty sweep (~3 min)
python e13_noise_aware.py             # noise-free vs noise-aware training, density-matrix noise (~1 h)
python e14_difficulty.py              # thinned counts and dropped types on the real datasets (~1 min)
python make_figures.py                # Figs 2-6 as PDF + 600-dpi PNG in figures/
cd .. && jupyter nbconvert --to notebook --execute --inplace quantum_seriation_benchmark.ipynb
```

Every script writes CSV files to `results/`; the notebook only reads them and draws the figures and
tables. Data are downloaded from CRAN (`archdata` 1.2-1, `folio` 1.5.1) and checked by SHA-256.
All random seeds are fixed (`experiments/common.py: SEED = 2026`).

### Layout

| Path | Contents |
| --- | --- |
| `qseriate/data.py` | Loaders for 9 published datasets with their ground truth and citations |
| `qseriate/dissim.py` | Brainerd–Robinson, Jaccard, chi-square distances |
| `qseriate/classical.py` | CA, spectral, optimal leaf ordering, 2-opt/Or-opt, Held–Karp (Numba) |
| `qseriate/qubo.py`, `anneal.py` | One-hot QUBO, simulated annealing (D-Wave-ready matrix) |
| `qseriate/gate.py` | PennyLane X- and XY-mixer QAOA, native compilation, Pauli-trajectory noise, CNOT counts |
| `qseriate/subspace.py` | Exact n!-dimensional simulator of XY-QAOA with adjoint gradients (n ≤ 10) |
| `qseriate/lns.py` | Hybrid quantum large-neighbourhood search (Q-LNS) and its controls |
| `qseriate/metrics.py` | Kendall τ_b / Spearman ρ, bootstrap CIs, Friedman + Holm-corrected Wilcoxon |
| `experiments/` | E1–E14 scripts and the figure/notebook builders |
| `tests/` | Unit and equivalence tests |
| `qubo_seriation_workflow.ipynb` | The earlier single-file prototype, kept for reference |

### Datasets

| Key | Dataset | n | Ground truth |
| --- | --- | --- | --- |
| compiegne | Compiègne, France (Lacroix 1997) | 5 | stratified periods |
| merzbach | Merzbach, Germany (Crema et al. 2016) | 8 | house-generation phases |
| boves | Boves, France (Racinet 2002) | 8 | dated periods |
| nelson | San Cristóbal, USA (Nelson 1916) | 10 | stratigraphy |
| zuni | Zuni, USA (Peeples & Schachner 2012), ≥ 50 sherds | 57 | mean ceramic date |
| bornholm | Bornholm, Denmark (Nielsen 1988) | 77 | Ørsnes sub-periods (partly circular) |
| farah | Tell el-Far'ah South, Levant (McClellan 1979) | 16 | none |
| mississippi | Central Mississippi Valley, USA (Lipo et al. 2015) | 20 | none |
| munsingen | Münsingen-Rain, Switzerland (Hodson 1968) | 59 | none |

---

## Part 2 · Layton: how useful are quantum algorithms for archaeology?

See [`Layton/README.md`](Layton/README.md) for the folder guide and how to reproduce each case. Extra
dependencies are listed in `Layton/requirements.txt`.

---

## Licence and citation

MIT for the code, and CC BY 4.0 for `results/`, `figures/` and the `Layton/` results and write-ups (see `LICENSE`).
The manuscript in `Layton/manuscript/` is excluded: all rights are reserved pending journal publication.
The datasets are not redistributed: they are downloaded from CRAN at run time. Third-party full texts used in the
review are not included either.

Cite via `CITATION.cff`. `.zenodo.json` holds the metadata for a Zenodo DOI: connect the GitHub repository to
Zenodo and make a release, after adding your ORCID.
