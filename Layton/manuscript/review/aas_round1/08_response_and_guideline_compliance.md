# Response to the AAS round-1 simulated review, and compliance with the AAS submission guidelines

Date: 2026-12-03. Revised file: `overleaf/main.tex` (backup of the previous version kept outside the repo). Guidelines: https://link.springer.com/journal/12520/submission-guidelines (read 2026-12-03).

## Required changes

| Ref | Change | Where |
|---|---|---|
| R1 | The independent-reference result now reads: optima tied CA on Compiègne and Boves and beat it only on Nelson; group means "rest on a single dataset". The sentence about merging or splitting ceramic phases is removed. Abstract restated the same way. Limitations updated. | Abstract; §4.2; Limitations |
| R2 | Title shortened to "How useful are quantum algorithms for archaeology? Three benchmarked case studies and a usefulness audit". §1 now says which case tests which level (Case 1 archaeological validity directly, Case 3 partly, Case 2 not). | Title; §1 |
| R3 | New paragraph after the matrix: the selection rule for the ten pairings, and why aDNA, isotope mixing models and large radiocarbon chronologies are expected to get the same verdicts (sampling/data volume → C2, C4), stated as untested. Fig. 2 caption points to the rule. | §5.1; Fig. 2 caption |
| R4 | Certification ranges stated per objective: path and linear to n = 21–23, inertia to n = 12. Abstract: "up to 21–23 assemblages (12 for one objective)". "At best return the exact optimum" qualified to where it can be certified. | Abstract; §4.2 |
| R5 | Merzbach marked † in Table 3, its uncertain independence explained, and excluded from both group means. | §3.2; Table 3 |

## Suggested changes

| Ref | Change |
|---|---|
| S1 | Non-superiority now judged from one-sided 95% upper bounds: 0.024 (pottery), 0.040 (glass), −0.020 (TRB); gain ≥ 0.05 excluded on all three unadjusted; with Bonferroni over three tasks, glass rises to 0.057. Extended-grid TRB one-sided bound 0.099. Sensitivity intervals labelled as two-sided. Computed from `case3_qml/results/tests.csv` (df = 49). |
| S2 | Noiseless XY-QAOA described: exact simulation in the valid-ordering subspace, n ≤ 10, p ≤ 4 (3 at n = 10). |
| S3 | Limitations: the usefulness ratings were made by one rater, not checked by a second. **Not done:** a second blind rater. |
| S4 | Grover crossover called optimistic (enumeration baseline) in §4.2 and Table 4 caption. **Not done:** branch-and-bound test. |
| S5 | Log vs log-ratio justified (same input for all models), Aitchison (1986) and Baxter & Freestone (2006, DOI checked on Crossref) cited; noted in Limitations. **Not done:** clr re-run of Case 3. |
| S6 | Conservator sentence softened: indirect change via humidity thresholds or inhibitor choice. |
| S7 | Who does the resource estimate (applicant; checked by an independent specialist), which Box 1 items a non-specialist can check (1–3, 5, 6, 10), and opportunity cost for heritage budgets. |
| S8 | TRB: nominally worse than RBF-SVM (p = 0.048) and logistic regression (p = 0.008) before correction. |
| S9 | JAMT template comment removed. **Not done:** reordering/shortening §5.4 (judged optional). |
| Editorial | Cristóbal accent; Fig. 1b "single hole" explained. Not done: shot count of noise-model runs, CCSD(T) frozen-core/basis (both in Online Resource 2/3). |

## AAS guideline compliance

| Requirement | Status |
|---|---|
| Original Paper; LaTeX allowed for mathematical content, Springer Nature template recommended | sn-jnl template |
| Title concise and informative | Shortened |
| Author, affiliations, corresponding e-mail, ORCID | Present |
| Abstract 150–250 words, no undefined abbreviations | 246 words; none undefined |
| 4–6 keywords | 6 |
| Max three heading levels | Two used |
| Line numbering | `lineno` class option added |
| References: name–year, Springer basic style, full DOI links | Kept the APA author-year style (`sn-apa`, `sn-apacite.bst`) by the author's choice: citations are name–year and DOIs are printed, but the reference-list layout is APA, not Springer basic. The publisher restyles references at production. |
| Figures: Fig1… names, 174 mm, captions without end punctuation, patterns not only colour | Met (line styles and F/N/U letters) |
| Supplementary files called "Online Resource", named ESM_n, each with title, journal, authors, affiliation, e-mail | ESM_1–7 rebuilt with the AAS journal name and new title |
| **Geographical coordinates (DMS) of the sites mentioned** | New Online Resource 7 (`site_coordinates/site_coordinates.csv` → `supplement/ESM_7.csv`). **Action needed:** the coordinates are approximate reference points (town or region) entered without a cited coordinate source; every row is flagged VERIFY. Check them against the sources or a gazetteer, or ask the handling editor to approve opting out for the regional datasets. |
| Statements and Declarations: competing interests, funding, ethics, consent, data, code, author contributions | Consent line added; data statement cites Online Resource 7 |
| Data availability statement; data citation with persistent identifier | Present. Recommended: archive the GitHub release on Zenodo and cite the DOI |
| LLM use documented in Methods | Present (§3.4 end, and declarations) |
| Author contributions and competing interests must also be entered in the submission system | Reminder for submission |

The manuscript could not be compiled here (no TeX installation). Citations, cross-references and braces were checked by script.
