# Rapid review: quantum algorithms applied to archaeology and cultural heritage

*Search date: 2026-11-29 · Review form: rapid review (chosen by the author) · Status: first pass, one reviewer*

Feeds Deliverable 1 of [`../scope_memo.md`](../scope_memo.md).

---

## 1. Headline

- **The literature is very small, very recent and mostly simulation-only.**
  - About 450 database records gave **8 studies** that apply or propose a quantum algorithm for an archaeological or
    heritage problem, plus 3 heritage context papers.
  - All 8 are from 2023–2026, and 7 of them are from 2025–2026.
- **Two of the four task strands have no studies at all.** No study applies a quantum algorithm to **seriation or any
  other chronological ordering**, and none to **Bayesian chronological modelling**. Within the searched sources and
  dates (§2), the project's Case 1 has no direct precedent.
- **Quantum machine learning is the only active strand.** It has 4 studies (images, pottery dimensions, lead-isotope
  provenance, multimodal image and caption data), all run on simulators with 3–10 qubits.
  - Where the abstract reports a classical baseline in enough detail, classical models are as good or better.
  - One study claims the quantum-hybrid model beats its baselines (Fan et al., 2026). The full text shows a gain of
    +0.7–1.0 % F1, scored on the same test split the settings were tuned on, with no variance reported. See
    [`fulltext_appraisal.md`](fulltext_appraisal.md).
- **Quantum simulation for materials has no heritage-specific study.** The closest work is industrial corrosion
  modelling, whose workflows and resource estimates carry over to Case 2. The best resource estimate available is
  2,292–38,598 logical qubits and about 10¹³–10¹⁶ T gates (Nguyen et al., 2026), which is far beyond today's
  hardware.

## 2. Protocol (rapid-review simplifications stated)

| Item | Setting |
|---|---|
| Question | Which studies apply, or propose applying, quantum algorithms (gate-based, annealing, quantum ML, quantum simulation) to archaeological or cultural-heritage problems, and what do they report against classical baselines? |
| Sources | OpenAlex (title and abstract search through its API); arXiv API; 4 general web searches as a supplementary check |
| Dates | No lower limit; searched 2026-11-29 |
| Language | English |
| Document types | Any: articles, conference papers, chapters, preprints. Data and code deposits were excluded. |
| Inclusion | (a) A quantum *computing* algorithm is applied, simulated or specifically proposed; **and** (b) the problem is archaeological, archaeometric or about material or digital cultural heritage |
| Adjacent evidence (kept separately) | Quantum algorithms applied to a problem that carries over directly to a project case study (for example corrosion chemistry for Case 2), with no heritage framing |
| Exclusion | "Quantum" used as a metaphor; QGIS (Quantum GIS); quantum sensing or instruments; quantum-inspired classical methods; data or code deposits with no paper |
| **Simplifications** | **One reviewer** (AI-assisted), with no second, independent screener. Screening by **title, then abstract**; **no full texts** were read. No citation chasing yet. No quality appraisal beyond source type. |

### Search strings and hits

The exact strings are stored in `search_log/openalex.json` (the `query` field) and `search_log/arxiv.json`.
OpenAlex does not support the `*` wildcard, so the strings spell out each word variant (archaeology, archaeological,
archeology, archeological).

| ID | Source | Strand | Search terms, simplified (full strings in the log) | Hits | Retrieved |
|---|---|---|---|---|---|
| S0 | OpenAlex | Core | quantum computing / algorithm / annealing / QML / QAOA / variational quantum **AND** archaeology / archaeometry / cultural heritage | 32 | 32 |
| S1 | OpenAlex | Optimisation | QAOA / quantum annealing / QUBO / quantum optimisation **AND** seriation / stratigraphy / Harris matrix / artefact / archaeology / fragment reassembly / cultural heritage | 103 | 103 |
| S2 | OpenAlex | Chronology | quantum Monte Carlo / amplitude estimation / quantum MCMC / quantum sampling / quantum computing **AND** radiocarbon / Bayesian chronology / chronological model / age-depth model / luminescence dating | 1 | 1 |
| S3 | OpenAlex | Quantum ML | QML / QNN / quantum SVM / quantum kernel / VQC **AND** archaeology / artefact / heritage / pottery / ceramic / provenance / manuscript / inscription | 241 | 200 |
| S4 | OpenAlex | Materials | VQE / phase estimation / quantum computer / quantum computing / quantum algorithm **AND** corrosion / pigment / patina / glass weathering / cultural heritage / racemization | 70 | 70 |
| AX0–AX3 | arXiv | All four strands | Same concepts, `all:` fields | 1 + 1 + 3 + 9 | 14 |
| W1–W4 | Web | Check | 4 queries (see §7) | — | — |

**Caveat on S3.** Only the top 200 of 241 records were screened, ranked by OpenAlex relevance. The unscreened tail
is a known gap.

### Screening flow

```
Records retrieved: OpenAlex 406 + arXiv 14 = 420
  -> removed at title screen (off-topic: "artifact" in the ML sense, other industries, metaphor): ~396
  -> abstracts screened: 24 unique records
       -> included, direct:        8
       -> included, context:       3  (heritage + quantum, but no algorithm applied to a heritage problem)
       -> adjacent evidence:       6 works (9 records; 3 duplicate pairs merged)
       -> excluded at abstract:    4  (reasons in §6)
Web searches: added no new eligible study; confirmed 2 already found
```

The title-screen count is approximate because records overlapping between strands were not deduplicated before
screening. The full record lists are in `search_log/`.

## 3. Included studies: direct applications

**Read scope.** D2, D3, D4 and D6 have been read in full text (D3 and D6 partly cut off). Their appraisal and
method weaknesses are in [`fulltext_appraisal.md`](fulltext_appraisal.md). D5, D7 and D8 have been read at abstract
level only, and D1 at metadata level only (paywalled, could not be retrieved); method weaknesses for those are **not
assessed**.

| # | Study | Heritage problem | Quantum method | Platform | Classical comparison (as the abstract reports it) |
|---|---|---|---|---|---|
| D1 | Guingo, de Souza, Krempser da Silva, Cisneiros & Portugal (2026). Image classification of archaeological artifacts using quantum neural networks. *Digital Applications in Archaeology and Cultural Heritage*. https://doi.org/10.1016/j.daach.2026.e00539 | Classifying images of artefacts | Quantum neural network | Not retrieved | **Abstract not retrievable** (publisher returned 403; none in Crossref or Semantic Scholar). A web-search summary says it compares against classical CNNs on a simulator, which is unverified. |
| D2 | Kayikci, Çokay Kepçe, Özden Gerçeker & Barceló (2026). Statistical analysis and machine learning based functional classification of SRSW pottery from Perge … *SSRN* (preprint). https://doi.org/10.2139/ssrn.6329483 | Classifying the vessel form of 949 Sagalassos Red Slip Ware sherds from rim diameter and wall thickness | Qiskit QSVC with a ZZFeatureMap on 2 features (about 2 qubits) | AerSimulator, 1,024 shots | **Classical is better.** Decision tree 72.63 % vs QSVC 52.11 % accuracy. Always guessing "bowl" would score 48.9 %. (full text) |
| D3 | Alviz-Meza, Valencia-Arias, Díaz & Rojas-Flores (2026). Quantum-kernel benchmark for isotopic provenance clustering in the Andes region. *Quantum Reports*, 8(3), 58. https://doi.org/10.3390/quantum8030058 | Lead-isotope provenance (1,522 measurements) | Fidelity quantum kernel, 3-qubit Pauli feature map | Simulation | **Mixed.** The quantum kernel had the best silhouette score only at k = 2. The classical four-cluster solution matches the known isotopic provinces better. The authors state there is no hardware speed-up. |
| D4 | Fan, Wang, Zhao & Zhou (2026). Multimodal cultural heritage image recognition based on quantum and classical multimodal fusion network. *npj Heritage Science*. https://doi.org/10.1038/s40494-026-02419-5 | Recognising heritage images from image and caption features | Hybrid quantum–classical fusion network | Not stated in the abstract | **Claims the quantum model wins.** "Superior compared with multiple strong baseline models" on two datasets the authors built themselves. Not checked against the full text. |
| D5 | Chiatto, Colace, Massa, Trezza, Troiano & Valentino (2025). From classical to quantum optimization: Enhancing cultural heritage visits through adaptive path planning. *IEEE QAI 2025*. https://doi.org/10.1109/qai63978.2025.00046 | Planning visitor routes inside an archaeological site | QAOA | Simulated, simplified instances | The classical method is described as having "issues". There is no quantitative head-to-head in the abstract. |
| D6 | Wang & Ha (2026). Simulation-based hybrid quantum–classical QAOA–QWS heuristic for tourist–scenic spot–ICH ternary matching in rural cultural tourism. *Discover Computing*. https://doi.org/10.1007/s10791-026-10791-w | Allocating intangible-heritage tourism resources | QAOA plus quantum walk search, on a QUBO | Simulation | **Claims the quantum model wins.** Highest mean normalised objective vs QAOA alone, simulated annealing, tabu search and a genetic algorithm (0.869 on the largest instance). |
| D7 | Yu & Wang (2023). Research on digitization of cultural relics based on nondestructive testing and quantum computer. *Frontiers in Artificial Intelligence and Applications*. https://doi.org/10.3233/faia230926 | Simulating relic material structure from non-destructive test data | "Quantum computer simulation", not specified | Conceptual | None |
| D8 | Isea (2026). Using quantum machine learning to resolve ambiguity in Aramaic. *European Journal of Applied Science, Engineering and Technology*. https://doi.org/10.59324/ejaset.2026.4(2).02 | Polysemy in Ancient Aramaic texts | Quantum NLP, 10-qubit variational model | Not stated | None reported |

### Context papers (included, no algorithm applied to a heritage problem)

- **C1.** Trček (2025). Heritage preservation in quantum computing era – reference procedures. *npj Heritage Science*.
  https://doi.org/10.1038/s40494-025-01782-z. Quantum computers as a *threat* to the cryptography that protects
  digital heritage.
- **C2.** Cuomo, Tortora, Del Prete, Loia & Papa (2026). Quantum-powered sustainable tourism: An ESG paradigm for
  overtourism and undertourism mitigation. In *De Gruyter* (ch. 16). https://doi.org/10.1515/9783111593814-021.
  Bibliometric analysis and proposals.
- **C3.** Waern (2026). From quantum readiness to cultural memory … *Zenodo* (position paper, not peer reviewed).
  https://doi.org/10.5281/zenodo.19643589

## 4. Adjacent evidence for Case 2 (quantum simulation of materials, not heritage)

| # | Study | System | What it gives the project |
|---|---|---|---|
| A1 | Nguyen, Watts, Link, Williams, Sanders, Elman, … Holmes (2026). Quantum computing for corrosion simulation: workflow and resource analysis. *npj Quantum Information*. https://doi.org/10.1038/s41534-025-01171-1 (preprint: arXiv:2406.18759, merged as a duplicate) | Mg and Nb alloys | **A fault-tolerant resource estimate**: 2,292–38,598 logical qubits and (1.04–1962) × 10¹³ T gates for high-accuracy ground-state energy estimation. A template for the Case 2 resource estimate. |
| A2 | Aguiar Hualde, Kowalik, Remme, Wolff, van Velzen & Killick (2024). Quantum computing in corrosion modeling: Bridging research and industry. *arXiv:2412.07933* | O₂ reduction on aluminium alloys | Selects multi-configurational geometries for quantum treatment; covers both near-term (NISQ) and fault-tolerant routes |
| A3 | Elgammal & Maußner (2024). A quantum computing approach to simulating corrosion inhibition. *arXiv:2412.00951*; also *ISC High Performance 2025*, https://doi.org/10.23919/isc.2025.11018263 (merged) | Triazole inhibitors on Al(111) | DFT with active-space embedding, then ADAPT-VQE, benchmarked against DFT. A worked workflow that can be copied at small scale. |
| A4 | Jain & Di Felice (2025). A quantum computational method for corrosion inhibition. *Journal of Chemical Theory and Computation*. https://doi.org/10.1021/acs.jctc.5c00469 | Benzotriazole on an Al alloy | Pipeline of mean-field calculation, embedding and VQE. Benzotriazole is also a standard **conservation** inhibitor for archaeological copper and bronze, which links directly to heritage. |
| A5 | Vaselnia, Khajeh Aminian & Dehghan Banadaki (2026). Integrated classical/quantum–classical neural networks, DFT, and experiments for predicting bandgap and color of CrₓSbₓTi₁₋₂ₓO₂ yellow-orange pigments. *Scientific Reports*. https://doi.org/10.1038/s41598-026-73340-x (SSRN preprint merged) | Modern ceramic pigments | Hybrid quantum ML for pigment colour. Quantum ML, not quantum simulation, but it touches pigments. |
| A6 | Keith, Orellana-Hormazabal, Montofré, Tapia-Zamora, Flores-Bustos & Flores-Bustos (2026). Analysis of quantum machine learning methods for geochemical pattern recognition. *IEEE Access*. https://doi.org/10.1109/access.2026.3717015 | Geochemical survey of 643 samples | A quantum ML clustering design close to archaeometric compositional data (relevant to Case 3) |

The A4 link (benzotriazole as a conservation inhibitor) is our own reading from conservation practice. It is not
stated in Jain & Di Felice (2025), so it needs a citation from the conservation literature before it goes in the
paper.

## 5. Synthesis by strand

### Strand 1: Combinatorial optimisation (seriation, stratigraphy, refitting)
- **No studies** apply quantum optimisation to seriation, Harris-matrix ordering or fragment refitting (S1, AX1 and
  W2 together).
- The only quantum-optimisation work with a heritage framing is **visitor logistics** (D5, D6). Both are
  simulator-only and small. Neither compares against an exact classical optimum.
- *Implication:* Case 1 would be the first quantum treatment of an archaeological *inference* problem in this
  strand. It would also be the first with exact classical optima, classical time-to-solution and hardware noise
  models.

### Strand 2: Bayesian chronology
- **No studies.** S2 and AX2 return only instrument physics, such as quantum-cascade-laser radiocarbon detection,
  which is out of scope as sensing.
- Any claim in the paper here has to come from general results on quantum speed-ups for Monte Carlo sampling, which
  are not yet collected. See §8.

### Strand 3: Quantum machine learning
- This is where all the activity is (D1–D4, D8).
- What the abstracts show:
  - every study is on a simulator with few qubits (3 in D3, 10 in D8);
  - the datasets are small and low-dimensional (2 features in D2, 3 isotope ratios in D3);
  - the classical baselines differ in strength from study to study.
- Where the classical comparison is reported in enough detail (D2, D3), classical methods match or beat the quantum
  models. D3's authors attribute any difference to the geometry of the feature space, not to a quantum speed-up.
- D4 and D6 claim the quantum model is better, but on datasets or instances the authors built themselves. Checking
  these against the full texts is the main to-do (§8).
- *Implication for Case 3:* the expected "no advantage" result has early support. A carefully controlled benchmark
  (matched model capacity, tuned classical baselines, cross-validation) would add something the strand currently
  lacks.

### Strand 4: Quantum simulation for archaeometric materials
- **No heritage-specific study.** D7 is conceptual and specifies no algorithm.
- Industrial corrosion work (A1–A4) gives both **workflows** (DFT, then active-space embedding, then VQE) and a
  **fault-tolerant resource scale** (A1).
- *Implication for Case 2:* frame it as moving these established workflows onto a heritage-relevant system, for
  example a copper or bronze corrosion product or a conservation inhibitor on copper, with a resource estimate in
  the style of A1.

### Overall
- **Geography is spread out:** Brazil, Türkiye and Spain, Peru and Colombia, China, Italy, Slovenia, Venezuela.
- **Time is concentrated in 2025–2026:** 7 of the 8 direct studies.
- This looks like an emerging field. No review, benchmark or usefulness framework exists for archaeology; C1 is the
  only review-style heritage paper, and it is about cryptography.

## 6. Excluded at abstract (with reasons)

| Record | Reason |
|---|---|
| "Qubit seriation: Improving data-model alignment using spectral ordering" (arXiv:2211.15978) | "Seriation" means ordering qubits; not archaeology |
| HeriLedger (Sensors, 2022) | Blockchain; quantum is mentioned only in passing |
| Rosyid & Akrom (2024), variational quantum algorithm for corrosion-inhibitor regression | Regression on tabular data; adds nothing to Case 2 beyond A1–A4 |
| Brahmbhatt (2026), VQE on transition-metal oxide clusters | Dataset deposit on Zenodo, not a paper |
| Web results: Academia.edu "quantum resonance" reading of Dighton Rock; nomadit "Quantum archaeology: a user's guide"; QGIS papers; a Patsnap market report; a slide deck on QNN for Egyptian site data | Not reliable scholarship; metaphorical use of "quantum"; not quantum computing; or not a citable study |

## 7. Supplementary web searches (2026-11-29)

| ID | Query |
|---|---|
| W1 | quantum computing archaeology application paper |
| W2 | quantum annealing OR QAOA seriation archaeology chronology |
| W3 | quantum computing cultural heritage review pigments conservation quantum chemistry |
| W4 | quantum machine learning archaeological pottery classification OR artifact classification quantum neural network |

Result: no new eligible study. W1 and W4 found D1 again.

## 8. Limitations and next steps

**Limitations**
- **One reviewer, abstract-level only.** Records may have been missed or misclassified. D1's abstract could not be
  read at all.
- **Two sources.** OpenAlex and arXiv only; no Scopus, Web of Science or Google Scholar. Conference proceedings in
  archaeological computing (for example CAA, the Computer Applications and Quantitative Methods in Archaeology
  conference) may be poorly indexed. Non-English work is not covered.
- **S3 was truncated** at 200 of 241 records.
- **Very recent work.** Several items are 2026 preprints and may change.

**Next steps (ranked)**
1. ~~Get the full texts of D2, D3, D4 and D6~~: done, see [`fulltext_appraisal.md`](fulltext_appraisal.md).
   Still to do: **D1** (ScienceDirect, paywalled; no open preprint found). Request a copy from the corresponding
   author or through interlibrary loan.
2. Citation chasing: backward and forward from D1–D4 and A1.
3. Add one more database (Scopus or Web of Science, if Duy Tan University has access) and Google Scholar's first 100
   results for S0.
4. Collect the general literature needed for Strand 2 (quantum speed-ups for Monte Carlo and MCMC) and for the
   usefulness criteria (data loading, dequantisation of quantum ML). This background is outside heritage but needed
   for the matrix.
5. Re-run the search before submission; all queries are saved in `search_log/`.

## AI-use disclosure

The searches, screening and this draft were produced with an AI assistant (Claude, Anthropic) on 2026-11-29. Every
record cited above was retrieved from OpenAlex, arXiv, Crossref or Semantic Scholar metadata during this session. No
reference was added from memory. The author should check each reference against its full text before citing it.

## 9. Update (2026-12-02): citation chasing and search update

Script: `citation_chase.py`. Backward and forward citation chasing from D1–D8 (OpenAlex `referenced_works` and `cites:`)
and a re-run of the five logged OpenAlex queries (all pages, which also covers the 41 records of S3 left unscreened in
the first search) gave 232 records not seen before (`search_log/chase_candidates.csv`). Title screening passed 5 to
abstract screening; 4 were excluded (classical deep learning for heritage images and texts, citing D4) and 1 was included:

| # | Study | Heritage problem | Quantum method | Platform | Classical comparison (as the abstract reports it) |
|---|---|---|---|---|---|
| D9 | Goshu & Ridwan (2026). Quantum-enhanced Ge'ez language processing and public engagement: a hybrid QML framework for low-resource heritage language revitalization in Ethiopia. *LingLit Journal*. https://doi.org/10.5281/zenodo.24618562 | Processing and restoring Ge'ez (Ethiopic) heritage texts | Variational quantum circuits and quantum kernels in a hybrid pipeline | Not stated (NISQ constraints mentioned) | SVM and lightweight transformer baselines named; no results reported in the abstract |

Screening was done with the AI assistant, as in the first search.
