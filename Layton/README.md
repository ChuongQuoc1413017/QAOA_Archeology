# Layton · How useful are quantum algorithms for archaeology?

A usefulness audit that widens the original QAOA seriation project (`../qseriate`, experiments E1–E14) into one
question:

> For which archaeological computational problems could quantum algorithms plausibly beat the best classical
> methods, under what resource assumptions, and would a better solution change the archaeological interpretation?

## Answer in brief

| Case | Task | Quantum approach | Result |
|---|---|---|---|
| 1 | Seriation (relative dating) | QAOA now; Grover search with fault tolerance | Not useful. Classical solvers finish in seconds. The QAOA noise-model run gives no valid orderings at n = 4. Grover never beats dynamic programming; for the inertia objective it wins only at n ≈ 16–19, with runs of days to decades. |
| 2 | Bronze-disease chemistry (CuCl, [CuCl₄]²⁻) | VQE now; phase estimation (QPE) with fault tolerance | VQE adds nothing. QPE goes beyond exact classical methods with about 1,400–5,100 logical qubits and hours to days per energy, but no advantage over approximate methods (DMRG, selected CI) has been shown: **not useful on current evidence, closest candidate**. |
| 3 | Classifying finds (pottery, glass, vessel form) | Quantum-kernel SVM | Not useful. Never significantly better than classical models, and 1–7 M shots per fit. |

The usefulness matrix rates 10 pairings of task and approach on five criteria: classical difficulty, type of
speed-up, resources, input/output cost and archaeological payoff. On current evidence none is useful; fault-tolerant chemistry comes closest.

## Folder guide

| Path | Contents |
|---|---|
| [`scope_memo.md`](scope_memo.md) | Research question, criteria C1–C5, scope, plan |
| [`lit_scan/`](lit_scan/) | Rapid review: protocol, screening, included studies (`rapid_review.md`); full-text appraisal (`fulltext_appraisal.md`); search logs and script (`search_log/`). Third-party PDFs are not included. |
| [`case1_resource_estimate/`](case1_resource_estimate/README.md) | Case 1: exact classical seriation solvers and the fault-tolerant Grover cost model. Near-term QAOA results come from `../results/` (E1–E14). |
| [`case2_chemistry/`](case2_chemistry/README.md) | Case 2: PySCF references, VQE and QPE resource estimates for bronze-disease chemistry |
| [`case3_qml/`](case3_qml/README.md) | Case 3: quantum-kernel vs classical classifiers with nested, repeated CV |
| [`usefulness_matrix/`](usefulness_matrix/README.md) | Matrix (`matrix.csv`, figure), verdict rule, decision flowchart, reporting checklist |
| [`notebooks/`](notebooks/) | Short notebooks, one per case plus a summary |
| [`notebooks/detailed/`](notebooks/detailed/) | **Start here.** Detailed notebooks explaining the data, steps, the role of quantum computing and the results; `_build/` regenerates them |
| [`manuscript/`](manuscript/) | Manuscript for the *Journal of Archaeological Method and Theory*: configuration, outline, argument, drafts, citation audit, simulated review, and `overleaf/` (LaTeX for Overleaf). **All rights reserved**; see `../LICENSE`. |

## Reproduce

```bash
pip install -r ../requirements.txt -r requirements.txt

# Case 1 (also needs ../qseriate)
cd case1_resource_estimate && python classical_exact.py && python estimate.py && cd ..

# Case 2: PySCF goes into a local virtual environment (see case2_chemistry/README.md)
cd case2_chemistry
python3 -m venv --system-site-packages .venv && .venv/bin/pip install --only-binary=:all: pyscf==2.15.0
.venv/bin/python classical_refs.py && .venv/bin/python vqe.py && .venv/bin/python resource_estimate.py && .venv/bin/python summarize.py
cd ..

# Case 3
cd case3_qml && python benchmark.py && python sensitivity_bandwidth.py && python classical_likeness.py && python make_figure.py && cd ..

# Matrix and notebooks
cd usefulness_matrix && python matrix.py && cd ..
cd notebooks/detailed && for f in *.ipynb; do jupyter nbconvert --to notebook --execute --inplace "$f"; done
```

Each case README gives the run times and the details.

## Manuscript (LaTeX)

`manuscript/overleaf/` holds `main.tex` (Springer Nature `sn-jnl` class), `references.bib`, the figures and a
`README.txt` with the Overleaf steps. To rebuild it from the Markdown draft, run:

```bash
cd manuscript && python build_tex_body.py && cd overleaf && python ../assemble_tex.py
```

Running `build_bib.py` regenerates the bibliography from Crossref.

## Caveats

- The rapid review was done by one reviewer with AI assistance, using OpenAlex and arXiv only. Guingo et al. (2026)
  was read at metadata level only.
- The Case 1 gate counts are hand counts, not compiled circuits.
- The Case 2 VQE is noiseless, and its molecules are models of what are really surfaces and solids.
- Eight book, chapter and thesis references still need checking against a library catalogue (listed in
  `manuscript/05a_citation_audit.md`).
- Parts of the review, code and text were produced with an AI assistant (Claude, Anthropic) and checked by the
  author. See the disclosures in each file.
