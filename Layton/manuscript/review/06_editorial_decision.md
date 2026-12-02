# Editorial Decision

## Manuscript Information
- **Title**: How useful are quantum algorithms for archaeology? A usefulness audit with three case studies
- **Author**: Quoc Chuong Nguyen
- **Review Round**: Round 1
- **Date**: 2026-12-02
- **Target venue**: `criteria_binding_unavailable` (no confirmed target supplied; panel configured field-general)

## Review Panel Provenance
| Axis | Observation |
|---|---|
| Role separation | Five roles (Journal-Fit Reviewer, R1 Methodology, R2 Domain, R3 Conservation chemistry, Devil's Advocate) plus synthesis, each written to its own card |
| Invocation-context freshness | Not fresh: all five seats and the synthesis were written sequentially in one session context |
| Peer-output visibility | Visible: later seats were written after earlier ones in the same context |
| Model family / provider | One family for all seats: Claude (Anthropic), model Opus 5.5 |
| Accountable human | None in the review loop; the author receives the output |
| Correlated-error disclosure | All seats share one model and one context, so their errors are likely correlated; agreement between seats is weak corroboration. The same assistant also edited this manuscript's figures and text earlier in this session, which is a further source of bias. |

Persona separation is not independence. Treat the consensus counts below as role coverage, not as independent votes.

## Decision
### Major Revision

The audit is timely and its framework (criteria C1–C5, the verdict rule, the robustness count, the flowchart and Box 1) is a useful contribution for archaeologists. The negative verdicts are broadly supported. The decision is Major Revision because the paper's only positive verdict is reached by applying its own rating rule inconsistently (validated Devil's Advocate CRITICAL issue), the central archaeological claim of Case 1 is reported on two of six referenced datasets, and the Case 3 parity claim is inferred from non-significant tests without intervals. All three can be repaired with the existing data and some added analysis or literature.

## Blocking Issues
1. **Chemistry verdict contradicts the rating rule** (DA-1, R1-W3, R3-W1, R3-W3). Validated.
2. **Seriation accuracy reported selectively; reference orders not described** (R2-W1, R2-W2, DA-4).
3. **Case 3 "no advantage" inferred from non-significance** (R1-W1).

## Reviewer Summary
| Seat | Recommendation | Main point |
|---|---|---|
| Journal-Fit Reviewer | Major Revision | Framework is the durable contribution; reframe the headline away from the chemistry exception; thin positioning; report-like lists |
| R1 Methodology | Major Revision | Sound protocol; add intervals and equivalence bounds; chemistry compared only with exact CI; validate AI screening |
| R2 Domain | Major Revision | C5 argument valuable; report all six referenced datasets and how references were built; cite baselines |
| R3 Conservation chemistry | Major Revision | Near-term verdict sound; stretched CuCl is not bronze-disease chemistry; computational details and DMRG comparison missing |
| Devil's Advocate | (no recommendation) | One CRITICAL (DA-1), four MAJOR (C1 near-definitional, overgeneralisation, selective reporting, single rater) |

## Consensus Analysis
### Points of Agreement
- **The positive chemistry verdict is not supported as rated** — DA-1, R1-W3, R3-W1, R3-W3; framing concern in EIC-W2 (5 of 5 seats touch it).
- **Case 1 archaeological evidence is too narrow** — R2-W1, R2-W2, DA-4 (2 seats).
- **The conclusion overstates its scope** — DA-3, DA-7, Journal-Fit Reviewer detailed comment on "milliseconds" (2 seats).
- **The near-term verdicts are well supported** — R1-S1, R3-S1, R2-S1 (3 seats).
- **The framework and robustness count are strengths** — EIC-S1, DA observation (2 seats).

### Below the Consensus Bar
- Validation of the AI-assisted screening (R1-W6 only).
- Independent rating of the matrix (DA-5; related R2-W4).
- Case 2 computational details (R3-W2 only; adopted because it is a reproducibility requirement).

### Points of Disagreement
- **Length.** The Journal-Fit Reviewer asks to move detail to the supplement (EIC-W4); R2 and R3 ask for added tables and details. **Editor's resolution:** add the required analyses in compact tables, and move secondary numbers (shot counts, gate counts, physical-qubit counts) to the Online Resources.
- **Whether chemistry can stay positive.** R1 and R3 allow that new evidence (DMRG/SCI comparison) could keep the verdict; DA-1 expects it to fall. **Editor's resolution:** the author chooses, but either path must make the matrix, abstract and conclusion consistent with the rule.
- **DA-2 (C1 is near-definitional).** No other seat raised it. **Editor's resolution:** accepted as a framing point, not a defect in the analysis; addressed as a suggested revision.

## Decision Rationale
DA-1 is validated: Table 1 defines C1 = F as requiring that approximate methods fail, and §4.3 states they remain strong competitors. Under the paper's own rule this removes the only positive verdict unless new evidence is added. This blocks acceptance. The other blocking issues concern evidence sufficiency for the paper's two central claims (C5 for seriation; parity for quantum kernels). None of the issues undermines the framework itself, and the negative verdicts for near-term methods are supported by all seats that assessed them, so rejection is not warranted.

## Required Revisions (Must Fix)
| Ref | Revision | Source | Location |
|---|---|---|---|
| R1 | Make the chemistry verdict consistent with the rating rule: add evidence that approximate methods (DMRG, selected CI) fail at the active spaces studied, or re-rate C1/C2 and revise the verdict, abstract, §5.1, §5.2 and §6 | DA-1, R1-W3, R3-W3 | Table 1; §4.3; Fig. 2 row 9; abstract; §6 |
| R2 | Replace or reframe the CuCl bond-stretch scan as relevant to bronze disease, or state it is a generic stress test | R3-W1 | §3.3; §4.3 |
| R3 | Report seriation accuracy for all six referenced datasets and all methods; state how each reference order was built and whether any derives from the frequencies being seriated | R2-W1, R2-W2, DA-4 | §3.2; §4.2 |
| R4 | Report confidence intervals for all Case 3 paired differences, define a smallest difference of interest, and frame the parity claim as equivalence or non-superiority | R1-W1 | §3.4; §4.4 |
| R5 | Add Case 2 computational details: basis, geometries, spin states, active-space selection and electron counts | R3-W2 | §3.3 (or a table) |
| R6 | Scope the conclusion and abstract to the tasks and families examined; correct "milliseconds" | DA-3, DA-7, EIC-W2 | Abstract; §6 |
| R7 | Give exact screening counts (PRISMA-style) and a check on the AI-assisted title screening (e.g. manual re-screen of a random sample) | R1-W6 | §3.1; §4.1; Online Resource 1 |

## Suggested Revisions (Should Fix)
| Ref | Revision | Source | Location |
|---|---|---|---|
| S1 | Position the audit in archaeological method-evaluation literature and cite the classical seriation baselines and software | EIC-W1, R2-W3 | §1; §3.2 |
| S2 | Convert most result and discussion lists into argued prose | EIC-W3 | §4–§5 |
| S3 | Move secondary numbers to the Online Resources | EIC-W4 | §4.2–§4.4 |
| S4 | Pre-specify the primary Case 3 comparison and apply Holm correction | R1-W2 | §3.4; §4.4 |
| S5 | Replace the 60 s simulator time with a hardware-time estimate or drop it | R1-W4 | §4.2 |
| S6 | State the QAOA configuration used on the noise model and whether shallower or mitigated circuits were tried | R1-W5 | §3.2; §4.2 |
| S7 | Describe the classical time extrapolations and show the crossover is insensitive to them | R1-W7 | §3.2; Fig. 1a |
| S8 | Give the C5 reason for every matrix row; align the Bayesian chronology rating with §5.2 | R2-W4 | Fig. 2; §5.1 |
| S9 | Obtain an independent rating of the matrix and report agreement | DA-5 | §5.1 |
| S10 | Address funders, heritage agencies and conservators as users of the flowchart and checklist | R2-W5, DA stakeholders | §5.3 |
| S11 | Restrict the chemistry verdict to copper-chloride corrosion, or support the pigment extension | R3-W4 | Fig. 2 row 9; §6 |
| S12 | Make Fig. 3 and the text agree on whether Q5 is a gate | DA-6 | §5.3; Fig. 3 |
| S13 | Acknowledge that C1 makes negative verdicts likely at archaeological sizes, and name problem classes that may grow large | DA-2 | §5.3; §5.4 |

## Revision Roadmap
Source-traceability: every row above cites the report and finding it comes from. No row was added by the synthesis. The roadmap is not ranked; the order follows the source reports.

## Response Letter Instructions
Respond to each R and S item: state the change and its location, or the reason for declining. For R1, state which path you chose.

## Closing (Major Revision)
The panel sees a useful and well-motivated audit. Addressing the blocking issues will make its framework and its verdicts consistent, which is what readers need from it.

## Attachment: Suggested-Reference Check (advisory, #1001)
The suggested-reference check did not run: the checker script is not included in this installation of the reviewer skill.

## Attachment: Reviewer Claim Check (advisory, #1002)
The reviewer claim check did not run: the checker script is not included in this installation. A simpler check was run instead: every quoted manuscript passage in the five reports was matched against `main.tex`; one unmatched quote was replaced by an absence anchor before synthesis.

## Attachment: Acronym Check (advisory, #849)
The acronym check did not run: the checker script is not included in this installation.
