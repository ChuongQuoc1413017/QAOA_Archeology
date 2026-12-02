# Phase 3 · Argument blueprint

*2026-12-02 · Built on the approved outline ([02_outline.md](02_outline.md))*

## Central claim

For archaeology, whether a quantum algorithm is useful depends on two things:
1. whether it offers a better-than-quadratic speed-up on a problem that is hard classically at archaeological sizes;
2. whether a better answer would change an archaeological conclusion.

Machine size and qubit counts are not what decides it. On current evidence, one family passes the first test:
fault-tolerant simulation of strongly correlated corrosion chemistry. No family passes the second test directly.

## Claim–evidence chains

| # | Claim | Evidence | Strength | Counter-argument and reply |
|---|---|---|---|---|
| C1 | The published record cannot settle usefulness: it is recent, small, simulator-only and weakly controlled. | Rapid review: 8 studies, 7 from 2025–26, 2–10 qubits; D2 below a decision tree; D4 +0.7–1.0 % F1 with no variance; D6 beaten by exact MILP. | Strong (counts) / moderate (appraisal of 4 full texts) | *"It's early days."* Agreed. That is why the paper judges the algorithm families, not the current papers. |
| C2 | For seriation, quantum optimisation is not useful now or with fault tolerance. | E1–E14: exact or best-known solutions in ≤ 2 s; P(valid) = 0 at n = 4 on the Fez noise model. Grover never beats Held–Karp or the subset DP; for inertia it wins only at n = 16–19, taking days to decades. | Strong | *"Better hardware will fix it."* The crossover depends on n! against √(n!) growth, so a 10× error in our model moves it by only 1–2 in n. A Toffoli 100× faster still leaves the window at n ≈ 16. |
| C3 | Optimising better does not give better chronologies. | Zuni: inertia 0.85 and path 0.22 against CA 0.95. E2: exact optima tie CA at n = 8 and are significantly worse at n = 12, 16 and 20. | Strong | *"Other objectives might do better."* Possibly, but that is an argument about modelling, which no solver addresses. |
| C4 | Quantum-kernel classification adds nothing to archaeometric classification. | Case 3: never significantly better; significantly worse on TRB with the pre-specified grid; at most equal once the bandwidth is extended; 1–7 M shots per fit against < 1 ms. Supported by Slattery et al. 2023 and Thanasilp et al. 2024. | Strong for these data | *"Larger datasets or better feature maps might help."* Data loading grows with n², and there is no known super-quadratic separation for classical data. |
| C5 | Fault-tolerant quantum chemistry is the one credible long-term case. | Case 2: QPE polynomial against exact CI combinatorial; 1.4k–5.1k logical qubits, hours to days. VQE adds nothing today. | Moderate, because approximate classical methods compete (Lee et al. 2023) | *"CCSD(T) or DMRG may already suffice."* Conceded. The verdict is "conditional", and a resource estimate is recommended before any project. |
| C6 | Even the credible case has only indirect payoff for archaeology. | Conservation decisions rest on experiment; molecular models are not surfaces; periodic models cost 10¹³–10¹⁶ T gates. | Moderate (reasoned) | — |
| C7 | A simple, explicit rule lets archaeologists screen claims. | The verdict rule reproduces all 10 verdicts. Flowchart; checklist drawn from gaps seen repeatedly in D2–D6. | Moderate | *"The criteria are subjective."* The rating rules are written down and applied mechanically; readers can re-rate. |

## Logical flow

Need (C1) → definitions (§2) → evidence by family (C2–C5) → payoff (C3, C6) → synthesis (matrix) → guidance (C7).

## Tone

Plain and evidential. The audit is fair to quantum computing: every choice that favours the quantum side is stated
(Case 1: known threshold, factories ignored; Case 3: the extended grid gives the quantum model more tuning).
Words such as "revolutionary", "promising" and "unprecedented" are avoided.
