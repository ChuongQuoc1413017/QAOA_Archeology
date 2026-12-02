# Plan: revision from the external JAMT review (2026-12-02)

Source: `/Users/chuongquoc/Desktop/JAMT_manuscript_review.md` (ChatGPT-generated review, in Vietnamese). Treat it as advice; verify every factual claim before using it.

Verified so far:
- Glowacki, D. M., Portman, K. A. & Field, S. (2026). Methods Matter: Assessing the Seriation Multiverse in the U.S. Southwest. *Journal of Archaeological Method and Theory* 34(2), article 33. https://doi.org/10.1007/s10816-026-09838-5 (Crossref and OpenAlex). The paper compares Pecos Classification, CA, uniform probability density analysis and a VEP Bayesian model on the Park Mesa data. The occupation histories differed in ways that changed the interpretive narratives. Differences came from inputs, phase definitions, type weighting and multicomponent sites, and were largest in periods of social change ("multiverse of possible histories").

Already addressed by the previous revision (only adjust wording): Case 2 bond scan framed as a generic test; QPE not claimed to beat approximate methods; Case 3 claims scoped to three tasks; the extended bandwidth grid named as extra tuning; extrapolation assumptions; the re-screen sample.

## To do (in order)

### A. Code
1. **Verdict rule in `Layton/usefulness_matrix/matrix.py`.** Split the verdict into a computational verdict (C1 and C2 gates; C4 = U removes an advantage end to end; C3 sets the horizon) and an archaeological verdict (C5 = U gives "computationally promising, no archaeological payoff"). Compute the robustness count (minimum number of one-level changes needed to reach a useful verdict) programmatically, not by hand. Add an evidence-level column (own case study / literature / theory). Regenerate `matrix.csv`, then run `manuscript/make_figures.py`.
2. **Case 2 approximate-method benchmark** (`Layton/case2_chemistry/approx_benchmark.py`). Try PySCF's built-in selected CI (`pyscf.fci.SCI`) on CuCl CAS(14,14) and CAS(20,20), and DMRG via `block2` (pip, into `case2_chemistry/.venv`) if disk space allows (≈5 GB free). Compare with CASCI where exact is feasible. Report energy, error and wall time. If it is not feasible, state it as a limitation.
3. **Case 1 reference-group analysis** (`Layton/case1_resource_estimate/reference_groups.py`, or under `experiments/`), using `results/e1_benchmarks.csv`. Groups: independent of the counts (Nelson strata, Compiègne strata, Boves dated periods); not independent (Zuni MCD, Bornholm typology); Merzbach = independence not established. Mean |τ_b| per method per group. Pre-computed: independent group CA 0.86, spectral 0.86, OLO 0.92, path 0.92, linear 0.91, inertia 0.91; dependent group CA 0.88, inertia 0.83, path 0.45. The finding: optima match or beat CA where the reference is independent, and CA wins where the reference is built from the same counts. This shows reference circularity.
4. **Citation chasing and appraisal** (`Layton/lit_scan/citation_chase.py`). Use the OpenAlex `referenced_works` and `cites:` filters for the eight included studies, screen the new records, and re-run the searches up to 2026-12-02. Build an appraisal table for all eight studies on six criteria (classical baseline, design/tuning, statistics, hardware, code/data, archaeological validity), using `lit_scan/fulltext_appraisal.md` and `rapid_review.md`. Put it in Online Resource 1, with one summary line in §4.1. Document the AI-screening procedure as it actually happened (no invented prompts).

### B. Manuscript (`Layton/manuscript/overleaf/main.tex`), keeping the length near 20 pages
1. Reposition: a framework for evaluating emerging computational methods in archaeology, tested on quantum computing. Keep the main title; consider a subtitle (ask the user).
2. §2.2: three levels (computational validity / archaeological validity / interpretive significance). Add a "Level" column to Table 1. Write the new two-part verdict rule (computational vs archaeological usefulness); C5 now has a role.
3. Abstract: "eight studies that apply or propose"; "all reported implementations ran on simulators"; add the broader methodological sentence; stay at or under 250 words.
4. Case 1: present the results by reference group; state that conclusions cover only the three objectives; keep "certified" and "best-known" optima distinct everywhere; add the interpretive consequences and cite Glowacki et al. (2026) in §1 and §5.
5. Case 2: rename to "copper–chloride models relevant to bronze corrosion"; add the approximate-method results or the limitation; say where the work complements archaeometry.
6. Case 3: classification accuracy is not provenance interpretation (uncertainty, overlapping categories, unknown sources); sensitivity to seeds and dimensions, if cheap.
7. Fig. 3 and text: Q3 → "established quantum advantage that remains plausible after the best classical algorithms and end-to-end costs"; Q4 → "cost of loading data and reading out results". Update `make_figures.py`.
8. §5.2: soften to "at the sizes and resource assumptions examined".
9. New §5.5, "Beyond quantum computing: lessons for computational archaeology": optimality ≠ validity; complexity ≠ progress; value depends on the question; apply to DL, ABM, survey optimisation, Bayesian chronology and network analysis.
10. Limitations grouped into five categories; new final message in the Conclusion.
11. To save space: shorten §2.1, and move the resource-accounting detail (oracle cost, error-correction overhead, success probability, parallelism) to Online Resource 2.

### B2. Journal submission guidelines (added by the user)
- Read https://link.springer.com/journal/10816/submission-guidelines (use the web-fetch agent or the built-in browser) and apply everything relevant to `main.tex`: abstract length, keywords, headings, declarations (the exact statement headings JAMT requires, e.g. Funding, Competing interests, Ethics, Data availability, Author contributions), reference style, figure and table requirements, title page, and any limits on word or page count. Check that `sn-jnl` with `sn-basic` is still the right class option.
- Author ORCID: 0000-0002-3260-9967. Add it to the author block in `main.tex` (use the sn-jnl ORCID mechanism if it has one; otherwise follow the guideline) and to `CITATION.cff` (`orcid: "https://orcid.org/0000-0002-3260-9967"`, replacing the "Add your ORCID" comment).

### C. Wrap-up
- Response letter `review/10_response_external_review.md`; rebuild `overleaf.zip`; check that the GitHub repository is public.
