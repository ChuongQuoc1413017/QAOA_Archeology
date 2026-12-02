# Devil's Advocate Review

## Calibration Status
`NOT_CALIBRATED`

## Strongest Counter-Argument
The paper's framework is built so that almost nothing can pass, and the one case that passes does so only by breaking the framework's own rule. C1 and C2 are defined against "the best classical method", which for every archaeological task is fast on small data; at archaeological sizes, the verdict "not useful" therefore follows from the definition, not from the case studies. The case studies mainly confirm what C1 already guarantees: classical solvers finish in seconds on 5–77 assemblages, so any quantum method must lose. Meanwhile the one positive verdict, fault-tolerant chemistry, is rated C1 = F and C2 = F by comparing quantum phase estimation with exact CI, although Table 1 requires that approximate methods also fail and the paper itself concedes they "remain strong competitors". Applied consistently, the rule would give N on both criteria and "not useful on current evidence" for chemistry as well, leaving the paper with ten negative verdicts. That might still be the right answer, but then the abstract and conclusion, which present chemistry as "the one credible long-term case", overstate the evidence. Conversely, a reader sympathetic to quantum computing could argue that the paper tests archaeological problems at today's sizes and ignores problems that would grow large (e.g. whole-regional seriations, large image corpora), so "no foreseeable route" is a generalisation from small instances. Either way, the headline sentence — that quantum algorithms are not useful for archaeology "and for most of those problems there is no foreseeable route" — is stronger than three small case studies can carry.

## Issue List

### CRITICAL
- **DA-1: The only positive verdict contradicts the paper's own rating rule.**
  **Dimension**: Argument Coherence
  **Evidence Anchor**: `text: Table 1 "exact and approximate classical methods fail or are too slow at real sizes"` versus `text: §4.3 "It is an advantage over exact methods, however."`
  **Why**: The rule requires C1 = F and C2 = F for usefulness. The evidence in §4.3 supports C1 and C2 only against exact methods. If C1 or C2 is N, the rule returns "not useful". The paper's own robustness analysis (§5.1) confirms that lowering either rating removes both positive verdicts. The headline result therefore rests on an inconsistent application of the framework.
  **Repair**: Either supply evidence that approximate methods fail for these systems, or re-rate and revise the abstract, matrix, §5.1, §5.2 and conclusion.

### MAJOR
- **DA-2: C1 makes the negative verdicts close to definitional.**
  **Dimension**: Argument Coherence
  **Evidence Anchor**: `text: §5.3 "At these sizes, classical methods that are exponential in theory are fast in practice."`
  **Why**: If archaeological instances are small by nature, C1 = U for every optimisation and learning task follows before any quantum method is tested. The paper should say that the case studies test whether this holds and where it might fail (large regional datasets, image archives), rather than present them as independent evidence.
- **DA-3: Generalisation from three small case studies to "no foreseeable route".**
  **Dimension**: Evidence Sufficiency / Overgeneralisation
  **Evidence Anchor**: `text: §6 "and for most of those problems there is no foreseeable route to usefulness."`
  **Why**: Three tasks, nine seriation datasets and three classification datasets cannot cover archaeology's computational problems (e.g. spatial analysis, agent-based simulation, phylogenetics of artefacts, large-scale remote-sensing). The limitation section names three families rated from literature only, but the conclusion speaks for all.
  **Repair**: Scope the conclusion to the tasks and families examined, and list unexamined problem classes in the limitations.
- **DA-4: Selective reporting of seriation accuracy.**
  **Dimension**: Cherry-picking
  **Evidence Anchor**: `text: §3.2 "Six datasets have an independent reference order"` (results shown for two)
  **Why**: The central C5 claim is illustrated with the dataset where CA wins most clearly; the one other dataset shown goes the other way. Without all six, readers cannot judge.
- **DA-5: The same actor designed the framework, rated every pairing and ran every case.**
  **Dimension**: Confirmation bias
  **Evidence Anchor**: `text: §5.1 "The ratings are our own"`
  **Why**: The robustness count helps, but no second rater or external rating was used, and the review was single-reviewer. A study arguing for controls should apply one to its own ratings.
  **Repair**: Have an independent rater (ideally one archaeologist and one quantum scientist) rate the matrix blind to the verdicts and report agreement.

### MINOR
- **DA-6: Flowchart Q5 is a gate in the figure but not in the text.**
  **Evidence Anchor**: `text: §5.3 "A problem passes only if the answers to questions 1--4 are no, yes, yes and yes."` versus `figure: Fig. 3 — Q5 "No" routes to "Check the claim very carefully"`
  **Why**: Readers will not know whether a problem that does not need fault tolerance passes or fails.
- **DA-7: Conclusion overstates classical speed.**
  **Evidence Anchor**: `text: §6 "Classical methods solve real instances in milliseconds."` versus `text: §4.2 "certify optimality up to n $\approx$ 21--23 in seconds to minutes"`

## Ignored Alternative Explanations/Paths
- Quantum-inspired classical algorithms (tensor networks, dequantised sampling) are excluded from the review but could be the realistic benefit of the field's interest; the paper could say so in the discussion.
- Value other than speed or accuracy (training, interdisciplinary funding, public engagement) is set aside; the paper should state that "useful" is defined only computationally.

## Missing Stakeholder Perspectives
- Funders and heritage agencies who receive quantum-heritage proposals: the paper's tools would serve them, but they are not addressed.
- Conservators: the chemistry verdict is framed for computational chemists; what a conservator should take from it is in one sentence.

## Unexamined Premise
- The premise that a usefulness audit should judge against today's archaeological problem sizes: the paper assumes these sizes are stable. Archaeological data volumes (remote sensing, large compositional databases) are growing quickly.

## Observations (Non-Defects)
- The robustness count in §5.1 is a good practice that other evaluative papers in archaeology rarely adopt.
- The paper's disclosure of AI assistance is clear and specific.
