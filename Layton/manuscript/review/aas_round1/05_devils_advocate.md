# Devil's Advocate Report

- **Manuscript**: How useful are quantum algorithms for archaeology? (AAS target, round 1)
- **Date**: 2026-12-03

## Strongest Counter-Argument

The paper's negative verdict is close to guaranteed by its design, so it tells us less than its title suggests. Its criteria judge a quantum approach against "the best classical method in use, approximate methods included" (§2.2), and C1 is favourable only if classical methods "fail or are too slow at real sizes". The case studies were then chosen from problems archaeologists already solve routinely: seriation of 5–77 units, classification of 48–118 finds, and molecules that CCSD(T) treats in under a second. Under those conditions every near-term pairing must fail C1, and every fault-tolerant pairing must fail on a quadratic speed-up or on an approximate method that already works. The authors know this; they write that C1 "is close to decisive for optimisation and learning tasks" because "archaeological datasets are usually small" (§5.3). But then the empirical work mostly confirms a premise rather than testing it. A sceptic could equally say that the audit asks the wrong question. Quantum computing will never help with today's small archaeological problems. The open question is whether there are archaeological problems that are not small: continental radiocarbon databases, ancient-genome population inference, landscape-scale remote sensing, large agent-based models. These are named only as out of scope or as Limitations, and none is rated with the same care. The ten pairings in Fig. 2 were selected and rated by the author alone. The headline that "none of ten task–approach pairings is useful" therefore says as much about which ten were chosen as about quantum computing.

## Issue List

| # | Severity | Dimension | Issue | Evidence Anchor |
|---|---|---|---|---|
| DA1 | MAJOR | Overgeneralisation / unsupported premise | The title and Conclusion speak of "archaeology", but the verdict rests on the unstated premise that the three cases (all small, routine problems) represent archaeological computation; the paper concedes they are "not a statistical sample" without saying what population they stand for. | `text: §5.5 "The three case studies are not a statistical sample of archaeological problems"` |
| DA2 | MAJOR | Selection / cherry-picking risk | The ten pairings in Fig. 2 were chosen and rated by one person; no selection rule is given for why these ten and not, e.g., aDNA inference or large Bayesian chronologies. The "none useful" headline depends on that choice. | `absence: §2.2 and §5.1 — expected a rule for selecting the ten pairings; checked §2.2, §5.1, Fig. 2 caption, Limitations` |
| DA3 | MAJOR | Logic chain | The abstract's archaeological-validity claim ("optima beat correspondence analysis where references were independent") is drawn from a single dataset that differs (Nelson, n = 10); two others tie. | `table: Table 3 — Compiègne and Boves tie; Nelson CA 0.73 vs optima 0.87–0.91` |
| DA4 | MINOR | Confirmation bias check | C5 (interpretive significance) is never rated favourable for any pairing, including where a better answer plausibly would change practice (W1 of the conservation seat); the rating is the author's, without archaeologist or conservator input. | `figure: Fig. 2 — column C5 contains no F` |
| DA5 | MINOR | Claim strength | "a quantum solver can at best return the exact optimum, which classical solvers already return" holds for n ≤ 22 (and n ≤ 12 for inertia), not for the n = 57–77 datasets, where only best-known values are available. | `text: §4.2 "a quantum solver can at best return the exact optimum, which classical solvers already return"` |

No CRITICAL issue: the paper's own hedges (§5.5 Limitations, "on current evidence", "examined here") prevent the core claim from failing outright.

## Ignored Alternative Explanations/Paths
- Larger archaeological problems (radiocarbon databases with 10^4–10^5 dates, aDNA kinship and admixture graphs, remote-sensing archives) where C1 might be favourable.
- Quantum-inspired classical algorithms (excluded from the review) may be the realistic transfer channel to archaeology and deserve one sentence.
- A positive role for quantum hardware as a benchmark generator is not considered (minor).

## Missing Stakeholder Perspectives
- Archaeologists and conservators as raters of C5: the interpretive-significance column is rated without them.
- Funders and agencies are named as beneficiaries of the flowchart, but the cost of the last step (commissioning resource estimates) is not assigned.

## Observations (Non-Defects)
- The paper's explicit statement of where its choices favour the quantum side is unusual and strengthens credibility.
- The "So what?" test is passed for the three-level evaluation framework, which is useful beyond quantum computing.
