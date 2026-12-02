# Response to the external review (JAMT_manuscript_review.md)

Date: 2026-12-02. Review: `/Users/chuongquoc/Desktop/JAMT_manuscript_review.md` (AI-generated, in Vietnamese). Section numbers refer to the revised `main.tex`. Items needing the author's action are marked ⚠.

We also applied the JAMT submission guidelines (read 2026-12-02 at link.springer.com/journal/10816/submission-guidelines). See the last section.

## Critical items (review §6)

| # | Point | Response |
|---|---|---|
| 1 | Usefulness definition and verdict rule disagree (C5 plays no role) | **Done.** The verdict rule is now two-part: a computational verdict (C1 and C2 as gates; C4 = U removes an advantage end to end; C3 sets the horizon) and an archaeological verdict (C5 = U means at most "computationally promising, with no archaeological payoff"). A pairing is useful only if both are positive (§2.2). Table 1 has a new "Level" column. The rule and the robustness counts are now computed in `usefulness_matrix/matrix.py`, with the new columns `computational_verdict`, `archaeological_verdict`, `evidence_level` and `steps_to_useful`. No verdict changed. The robustness counts are now computed rather than hand-counted: 2 for the chemistry pairings, 3 for inertia seriation, 4 for routing, Bayesian chronology and VQE, 5–6 for the rest (§5.1). |
| 2 | Rapid review coverage | **Done.** New script `lit_scan/citation_chase.py` does backward and forward citation chasing for all included studies through OpenAlex. It also re-runs every logged query with all pages, which covers the 41 records of S3 that were never screened before. That gave 232 new records; 5 reached abstract screening and 1 was included: Goshu & Ridwan (2026), quantum ML for Ge'ez heritage texts. Nine studies now; abstract, §1, §4.1 and Table 2 updated. ⚠ This screening was also AI-assisted. Its decisions and notes are in `lit_scan/search_log/chase_candidates.csv`; check the five abstract-level decisions yourself. |
| 3 | Case 2 lacks an approximate-method benchmark | **Done (partly).** New script `case2_chemistry/approx_benchmark.py` runs selected CI (PySCF) on the Case 2 active spaces. Results: within 0.05 mHa of exact on CuCl CAS(14,14) in 2 s (exact takes 34 s); within 0.003 mHa on [CuCl₄]²⁻ CAS(21,13); on CuCl CAS(20,20) (3.4 × 10¹⁰ determinants) the energy changes by 0.8 mHa between the last two thresholds, after under 5 min on a laptop. QPE for the same space would take about 2 h on about 1,000 logical qubits (§3.3, §4.3, §5.2). DMRG was not run: installing `block2` was blocked by this environment's permission settings. It is stated as a limitation. |
| 4 | Archaeological interpretation is thin | **Done.** Case 1 now analyses accuracy by how each reference order was built (new script `case1_resource_estimate/reference_groups.py`). Where the reference is independent of the data, the exact optima beat CA (0.91–0.92 vs 0.86); where it is built from the same finds, CA wins (0.88 vs 0.82, and 0.45 for the path optimum). §4.2 ties this to Glowacki et al. (2026) and gives the interpretive consequence: about two vs about six of 45 level pairs out of order on Nelson. Case 3 has a new paragraph, "Accuracy is not provenance" (§4.4). Case 2 has a sentence on where computation complements archaeometry (§5.3). |

## Major items

| # | Point | Response |
|---|---|---|
| 5 | Flowchart Q3 too rigid; Q4 framed as data size | **Done.** Q3 now asks whether a quantum advantage is established that remains plausible after the best classical algorithms and end-to-end costs. Q4 now asks whether the costs of loading data and reading out results are small. Changed in Fig. 3 (`make_figures.py`) and §5.3. §5.2 is softened to "at the sizes and resource assumptions examined here", and adds that practicality depends on the whole cost of the algorithm, not its complexity class. |
| 6 | Group the seriation references by quality | **Done** (see 4). Three groups: independent, dependent, and not established (Merzbach). |
| 7 | Separate computational from archaeological validity | **Done.** §1 introduces three levels (computational validity, archaeological validity, interpretive significance), and §2.2 maps the criteria onto them. |
| 8 | Chemistry models do not represent bronze disease | **Done.** Case 2 is renamed "copper–chloride models relevant to bronze corrosion" in the abstract, the section titles and the matrix. |

## Moderate items and other points

| Point | Response |
|---|---|
| Reposition the paper (review §8, Revision 1) | **Done, adjusted to JAMT's editorial line.** The guidelines say that review articles and frameworks "proposed by a single author for others to adopt" do not fit JAMT. So the paper is framed as an empirical evaluation; the criteria are derived from the case studies. New subtitle, chosen by you: "An empirical evaluation of computational advantage and archaeological validity in three case studies". |
| New §5.5 on lessons for computational archaeology (Revision 5) | **Done.** Three lessons: optimality is not validity; sophistication is not progress; value depends on the question. Applied to deep learning, ABM, survey optimisation, Bayesian chronology and network analysis. |
| Limitations grouped (review §5.2) | **Done.** Five groups in §5.4, including that the three cases are not a statistical sample of archaeology. |
| New closing message (review §5.3) | **Done** (§6, last sentence). |
| Abstract wording (review §3.1) | **Done.** "apply or propose"; "every reported implementation ran on a classical simulator"; closing methodological sentence. QAOA is spelled out, because JAMT bans undefined abbreviations in the abstract. 246 words. |
| AI-screening procedure (review §3.4A, issue 2) | **Done**, as far as the facts allow. §3.1 says the assistant applied the criteria to each record and gave a decision and reason, and that these are listed in Online Resource 1. The actual prompts were not recorded, so none are invented. |
| Appraisal table for all studies (review §3.4A, issue 3) | **Done.** `lit_scan/appraisal_table.md`, six criteria × nine studies, summarised in §4.1. |
| Conclusions limited to three objectives (Case 1, issue 2) | **Done** (§4.2). |
| Certified vs best-known optima | Kept distinct in Table 3 (caption) and the abstract ("certified" refers only to sizes where the dynamic programmes prove optimality). |
| Resource-accounting table for Grover (Case 1, issue 3) | **Not added to the main text**, to stay near the page limit. The assumptions are listed in §3.2, and full details are in Online Resource 2 (`case1_resource_estimate/estimate.py`). |
| Case 3 sensitivity to seeds, dimensions, qubits | **Not run.** Dimensions (4 vs 8) and the bandwidth range are already part of the nested tuning, and shots were tested. Seed sensitivity is left as a limitation. |
| Confidence level per rating | Partly. Each row now records its evidence level (case study / literature / theory) in `matrix.csv`, and the verdict wording follows it. |
| GitHub and Online Resources accessible (review §6, §8) | ⚠ **https://github.com/ChuongQuoc1413017/QAOA_Archeology returns 404 publicly.** The repository is private or not pushed. Make it public (or push the `Layton` folder) before submission, because the Code availability statement points there. |

## JAMT submission guidelines applied

- **References:** APA 7 author–date → class option changed from `sn-basic` to `sn-apa` (`sn-apacite.bst` from the Springer template v12). DOIs stay in the bib entries.
- **Title page:** ORCID 0000-0002-3260-9967 is added under Statements and Declarations ("Author information") and in `CITATION.cff`. The `sn-jnl` `\orcid` macro needs a logo file that the template does not ship, so it was not used, to avoid a compile error. ⚠ Also enter the ORCID in the submission system.
- **Abstract** 150–250 words with no undefined abbreviations: 246 words, QAOA spelled out. **Keywords** 4–6: 6.
- **Statements and Declarations** (exact heading required): Funding, Competing interests, Ethics approval, Data availability, Code availability, Author contributions (CRediT terms), Author information (ORCID), Use of AI tools.
- **LLM use documented in Methods:** §3.1 (screening) and §3.5 (code and drafting), as well as in the declarations.
- **Figures:** drawn at 174 mm with 8 pt sans-serif lettering, named `Fig1.pdf`–`Fig3.pdf`. Captions have no full stop at the end. Patterns are used as well as colour (line styles, markers, F/N/U letters).
- **Headings:** no more than three levels (unchanged).
- **Supplementary files:** cited as "Online Resource n". ⚠ When you upload them, name the files `ESM_1…ESM_6`, and put the article title, journal, author name, affiliation and email inside each file, as the guidelines ask.
- Author contributions and competing interests must also be entered in the submission interface.

## Update (2026-12-03), after the page limit was lifted
- **Resource-accounting table for Grover (Case 1, issue 3):** now in the main text as Table 4. It gives Grover iterations, Toffoli gates per iteration, total Toffoli gates, logical qubits, physical (data) qubits, and quantum and classical run times for n = 10–20, and says what is excluded (magic-state factories, routing, repeated threshold searches).
- **QUBO penalty construction (review §7):** §3.2 and §4.2 now report the penalty-sensitivity test (experiment E12). With simulated annealing, a penalty of at least half the proven bound always gave valid orderings, a penalty of a tenth or less never did, and the heuristic default left up to 88 % of reads invalid on some Zuni subsets.
- **Limitations (review §5.2):** restored as five labelled groups (§5.5). They now also mention that Case 3 was not repeated with other seeds or feature dimensions, and that selected CI did not converge for the largest [CuCl₄]²⁻ space.
- **Glowacki et al. (2026)** is now cited in the Discussion (§5.4) as well as the Introduction and Results.
- **Passages restored:** context on hype (Hoefler et al. 2023) in §1; input/output costs of quantum ML (Aaronson 2015; Tang 2019; Huang et al. 2021) in §5.2; flowchart question 5 and the use of the flowchart by funders and conservators in §5.3; the adoption sentence in §5.4; the out-of-scope note.
