# Phase 1 · Source corpus

*2026-12-02 · Phase 1 skipped under Checkpoint Rule 5: the author already holds the sources (rapid review, full-text
appraisal and case-study reference lists in `Layton/`). This file only collects them and marks their status.*

Status codes:
- **V**: metadata checked against Crossref, arXiv or Semantic Scholar on 2026-11-29.
- **V\***: checked, but parts of the author list or the pages were filled in from memory.
- **M**: metadata only; the abstract or full text could not be read.
- **TBV**: a standard background reference added for the manuscript, not yet checked. Phase 5a checks every TBV entry.

## A. Studies in the rapid review (Layton/lit_scan)

| Key | Reference | Status | Used in |
|---|---|---|---|
| D1 | Guingo et al. (2026), *DAACH*, doi:10.1016/j.daach.2026.e00539 | M | §4.1, Table 1 |
| D2 | Kayikci et al. (2026), SSRN, doi:10.2139/ssrn.6329483 | V (full text) | §4.1, §4.4 |
| D3 | Alviz-Meza et al. (2026), *Quantum Reports* 8(3) 58 | V (full text, partial) | §4.1, §4.4 |
| D4 | Fan et al. (2026), *npj Heritage Science*, doi:10.1038/s40494-026-02419-5 | V (full text) | §4.1, §5.3 |
| D5 | Chiatto et al. (2025), IEEE QAI | V (abstract) | §4.1 |
| D6 | Wang & Ha (2026), *Discover Computing* | V (full text, partial) | §4.1, §5.3 |
| D7 | Yu & Wang (2023), *FAIA* | V (abstract) | §4.1 |
| D8 | Isea (2026), *EJASET* | V (abstract) | §4.1 |
| C1 | Trček (2025), *npj Heritage Science* | V | §5.1 |
| C2 | Cuomo et al. (2026), De Gruyter chapter | V | §4.1 (count only) |
| C3 | Waern (2026), Zenodo | V | §4.1 (count only) |
| A1 | Nguyen et al. (2026), *npj Quantum Information* | V\* | §4.3, §5.1 |
| A2 | Aguiar Hualde et al. (2024), arXiv:2412.07933 | V | §2.1 |
| A3 | Elgammal & Maußner (2024/2025) | V | §2.1 |
| A4 | Jain & Di Felice (2025), *JCTC* | V | §2.1, §4.3 |
| A5 | Vaselnia et al. (2026), *Sci. Rep.* | V | §4.1 (adjacent) |
| A6 | Keith et al. (2026), *IEEE Access* | V | §4.1 (adjacent) |

## B. Case-study and matrix references (Layton/case*/README.md, usefulness_matrix/README.md)

Quantum computing: Ambainis et al. 2019 (V\*); Babbush et al. 2021 (V\*); Boyer et al. 1998 (V\*); Dürr & Høyer 1996
(V); Gidney 2018 (V\*); Zalka 1999 (V\*); Havlíček et al. 2019 (V\*); Schuld 2021 (V\*); Shaydulin & Wild 2022 (V);
Slattery et al. 2023 (V\*); Thanasilp et al. 2024 (V); Lee, J. et al. 2021 (V\*); Lee, S. et al. 2023 (V\*); von
Burg et al. 2021 (V\*); Reiher et al. 2017 (V\*); Montanaro 2015 (V); Aaronson 2015 (V).

Classical algorithms and chemistry: Bellman 1962 (V\*); Held & Karp 1962 (V\*); George & Pothen 1997 (V\*); Vogiatzis
et al. 2017 (V); Nadeau & Bengio 2003 (V).

Archaeology and conservation: Scott 2000 (V); Bronk Ramsey 2009 (V); Tubb et al. 1980 (V); Baxter 1994 (archdata
documentation); Carlson 2017 (archdata documentation); Jackson 1992 (archdata documentation); Madsen 1988 (archdata
documentation).

## C. Dataset sources for Case 1 (from `qseriate/data.py`)

Nelson 1916; Crema et al. 2016 (Merzbach); Lacroix 1997 (Compiègne); Racinet 2002 (Boves); Nielsen 1988 and Ørsnes
1966 (Bornholm); Peeples & Schachner 2012 (Zuni); Hodson 1968 and Kendall 1971 (Münsingen-Rain); Lipo et al. 2015
(Mississippi); McClellan 1979 (Tell el-Far'ah South). All TBV.

## D. Background references to add (TBV)

| Topic | Reference | Section |
|---|---|---|
| Seriation history and method | Petrie 1899; Brainerd 1951; Robinson 1951; Kendall 1971; O'Brien & Lyman 1999; Liiv 2010; Hahsler, Hornik & Buchta 2008 | §1, §2.1 |
| Correspondence analysis in archaeology | Baxter 1994 (already in B); Baxter 2003 | §3.2 |
| Quantum computing overviews | Preskill 2018 (NISQ); Bharti et al. 2022; Cerezo et al. 2021 | §2.1 |
| Assessing quantum advantage | Hoefler, Häner & Troyer 2023 (*Commun. ACM*); Babbush et al. 2021 (in B) | §1, §5.2 |
| Algorithms | Grover 1996; Farhi, Goldstone & Gutmann 2014 (QAOA); Hadfield et al. 2019 (XY mixers); Peruzzo et al. 2014 (VQE); Kitaev 1995 (QPE) | §2.1, §3 |
| Dequantisation and data | Tang 2019; Huang et al. 2021 (power of data) | §5.2 |
| Quantum chemistry | McArdle et al. 2020 | §2.1 |
| Bronze disease and inhibitors | Scott 2002 (*Copper and Bronze in Art*); Madsen 1967 (benzotriazole, *Stud. Conserv.*) | §3.3 |
| Software | Qiskit; PennyLane; PySCF (Sun et al. 2018, 2020); scikit-learn (Pedregosa et al. 2011) | §3 |

## E. Gaps carried into the manuscript

- D1 is cited from its metadata only; the paper will say so.
- The search covered OpenAlex and arXiv only; this is stated as a limitation (§5.4).
- No search was run in the JAMT archive or the CAA proceedings. A quick check before submission is advisable.
