# Editorial Decision

## Manuscript Information
- **Title**: How useful are quantum algorithms for archaeology? An empirical evaluation of computational advantage and archaeological validity in three case studies
- **Target**: *Archaeological and Anthropological Sciences*, Original Paper
- **Version reviewed**: `overleaf/main.tex`, 2026-12-03 01:11
- **Round**: 1 (AAS target)

## Review Panel Provenance

| Axis | Observation |
|---|---|
| Role separation | Five role prompts (Journal-Fit, R1 Methodology, R2 Domain, R3 Conservation, Devil's Advocate) plus a separate synthesis step |
| Invocation-context freshness | Not fresh: all seats ran inline, in sequence, in one session context |
| Peer-output visibility | Later seats could see earlier seats' reports in context; not blinded |
| Model family | Claude (Opus 5.5), all seats |
| Provider | Anthropic, all seats |
| Accountable human | The author (requester); no human reviewer |

Correlated-error disclosure: all five seats share one model family and one context, so their agreements are not independent corroboration. Treat consensus counts as convergence of roles, not of independent reviewers. Calibration status: `NOT_CALIBRATED`. Criteria binding: `criteria_binding_unavailable` (no Target Criteria Brief).

## Decision

### Minor Revision

All five seats judge the core findings sound and the methods fair; no seat raises a Critical issue. Two Major points are corroborated across seats. The archaeological-validity claim rests on one dataset, and the scope is narrower than the AAS readership and the title imply. Both can be repaired by rewriting and do not need new analyses. Several smaller precision fixes follow from checks against the repository.

## Blocking Issues

None. No Critical finding; the Devil's Advocate filed no CRITICAL item.

## Reviewer Summary

| Seat | Recommendation | Confidence | Core view |
|---|---|---|---|
| Journal-Fit (EIC) | Minor Revision | 4 | Good fit; widen scope to anthropological sciences, align title |
| R1 Methodology | Minor Revision | 4 | Fair tests; tighten certification, equivalence and QAOA-depth claims |
| R2 Domain | Major Revision | 4 | Archaeological-validity claim on one dataset; Merzbach; log-ratio |
| R3 Conservation | Minor Revision | 4 | Chemistry sound; conservation claim too strong; stakeholder costs |
| Devil's Advocate | 3 MAJOR, 2 MINOR, 0 CRITICAL | — | Verdict largely follows from case selection |

## Consensus Analysis

### Points of Agreement (Consensus)
- **C-A. Archaeological-validity claim overgeneralised from Nelson** — R2 W1 (Major), DA3 (Major), EIC W2 (Minor, title/level claim), DA5 (Minor, related). 3 seats.
- **C-B. Scope narrower than "archaeology"/AAS readership; ten pairings chosen without a rule** — EIC W1 (Major), DA1 (Major), DA2 (Major), R2 W4 (Minor, Bayesian chronology). 3 seats.
- **C-C. Interpretive-significance (C5) ratings rest on the author alone and understate conservation relevance** — R3 W1, DA4, R1 W4 (single rater). 3 seats.
- **C-D. Strengths**: strong classical baselines and disclosed quantum-favouring choices (EIC S1/S3, R1 S1/S2); useful guidance (EIC S2, R3 S2); reference-dependence point (R2 S1).

### Below the Consensus Bar
- R1 W1 (inertia certified only to n = 12), W2 (equivalence statistics), W3 (QAOA depth), W5 (enumeration baseline).
- R2 W2 (Merzbach), W3 (log-ratio transform).
- R3 W2, W3 (stakeholder cost).
- EIC W3 (JAMT traces).

### Points of Disagreement
- **Severity of C-A**: R2 rates it Major; EIC rates the related title issue Minor. Resolution: Major, because the abstract presents a single-dataset result as a pattern. Remedy is rewording, so it does not raise the decision above Minor Revision.

## Decision Rationale

The quantum verdicts are well supported and conservatively framed, and no seat found an error that invalidates them. The decision-bearing problems concern how far the archaeological claims and the scope extend beyond the evidence. Both are corrected by restating claims and adding a scoping paragraph. The R2 recommendation of Major Revision is weighed but not adopted: its decisive item (W1) has a rewording remedy that needs no new data.

DA CRITICAL adjudication: none filed.

## Required Revisions (Must Fix)

| Ref | Item | Location | Source |
|---|---|---|---|
| R1 | Restate the independent-reference result as one dataset differing (Nelson) and two ties; show or drop the phase merge/split claim | Abstract; §4.2 para 2; Table 3 | R2 W1, DA3 |
| R2 | State which case tests which of the three levels, and align the title or §1 claim accordingly | Title; §1 para 3 | EIC W2, DA3 |
| R3 | Add a scoping paragraph on anthropological-sciences problems (aDNA, isotopes, large radiocarbon/Bayesian models) and whether C1 changes there; give the rule by which the ten pairings were chosen | §5.1 or §5.5; Fig. 2 caption | EIC W1, DA1, DA2, R2 W4 |
| R4 | Restrict "certified exact optima for up to about 22" to path and linear; give inertia's range (n = 12) | Abstract; §4.2 para 1; §4.2 last para of Case 1 | R1 W1, DA5 |
| R5 | State Merzbach's reference status and its exclusion from group means | §3.2; Table 3 | R2 W2 |

### Required Item Details
- R1: Suggested wording: "optima matched CA on two independently dated datasets and beat it on one (Nelson's strata)".
- R3: One paragraph is sufficient; an extra Fig. 2 row is optional.

## Suggested Revisions (Should Fix)

| Ref | Item | Location | Source |
|---|---|---|---|
| S1 | Use one-sided non-superiority bounds at the 0.05 margin and say whether they are multiplicity-adjusted | §4.4; Limitations | R1 W2 |
| S2 | Describe noiseless XY-QAOA depth (p ≤ 4) and exact subspace simulation | §3.2 | R1 W3 |
| S3 | Report that a second rater did not rate the matrix (or add one) | §5.1; Limitations | R1 W4, DA4 |
| S4 | Call the Grover crossover an optimistic lower bound for quantum against enumeration | §4.2; Table 4 caption | R1 W5 |
| S5 | Use or justify log-ratio (clr) transforms; cite Aitchison | §3.4 | R2 W3 |
| S6 | Soften "would not change what a conservator does" to indirect change via storage thresholds or inhibitor choice | §5.3 | R3 W1, DA4 |
| S7 | Say who performs the resource estimate in Fig. 3 and which Box 1 items a non-specialist can verify; add a sentence on opportunity cost | §5.3; Fig. 3 | R3 W2, W3 |
| S8 | Say the quantum kernel is nominally worse on TRB (p = 0.048 vs RBF-SVM; p = 0.008 vs logistic regression, unadjusted) | §4.4 | R1 detailed comments |
| S9 | Remove the JAMT template comment; bring archaeometric guidance forward and shorten §5.4 | `main.tex` line 1; §5.3–5.4 | EIC W3 |

Editorial items (Priority 3): accent in "Cristóbal"; explain "single hole" in Fig. 1b; shot count for noise-model runs; frozen core/basis for the CCSD(T) correlation figure; consider adding "archaeological science" as a keyword.

## Revision Roadmap

Rows R1–R5 and S1–S9 above, in source order. Source-traceability checklist: every row cites at least one seat finding; no row is introduced by the synthesis.

## Response Letter Instructions
Answer each R and S row with: what was changed, where, and the new wording; for any row not adopted, give the reason.

## Closing (Minor Revision)
The panel considers the manuscript a useful and careful contribution for AAS. With the claims about archaeological validity and scope brought into line with the evidence, it should be ready for submission.

## Appendix: Full Reviewer Reports
`01_journal_fit_reviewer.md`, `02_reviewer1_methodology.md`, `03_reviewer2_domain.md`, `04_reviewer3_conservation.md`, `05_devils_advocate.md` in this folder.

## Attachment: Suggested-Reference Check (advisory, #1001)
The suggested-reference check did not run: the plugin's `scripts/` directory is not installed in this environment. R2 suggested Aitchison (1986), Baxter & Freestone (2006), Halekoh & Vach (2004) and Buck & Sahu (2000); verify them before citing.

## Attachment: Reviewer Claim Check (advisory, #1002)
The reviewer claim check did not run: `scripts/audit_panel_claims.py` is not installed. Several findings were checked by hand against the repository during the review (classical timing ranges, reference groups, test p-values, QAOA code).

## Attachment: Acronym Check (advisory, #849)
The acronym check did not run: `scripts/check_acronyms.py` is not installed.
