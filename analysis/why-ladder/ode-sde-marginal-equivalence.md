# Why Deterministic Flows and Noisy Reverse Diffusion Share the Same Marginal Snapshots

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit6s184-ode-sde-equivalence`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/sec04_conditional_vs_marginal.txt`
- **SHA-256:** `3d44414b55d9425b545eefdd024613a701ca695448832114d7565a6842b59bcd`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Converting a forward-reverse SDE into the probability-flow ODE subtracts half the score-weighted diffusion term from the drift.
2. **Why it helps:** Both the noisy random-walk sampler and the deterministic ODE produce the exact same probability distribution at every time t, letting practitioners trade fast deterministic sampling against noise-forgiving stochastic sampling.
3. **Why that matters (`feedback_or_delay` limit):** Deterministic flows allow exact likelihoods and fast few-step solvers, while adding noise during sampling helps wash out small model errors accumulated along the way.
4. **Simple picture:** Two crowds crossing a plaza—one walking in smooth straight lanes, the other jittering randomly—yet an aerial photo taken at any second shows the exact same crowd density.
5. **Disproof test:** If the learned score has systematic bias, the deterministic ODE accumulates that drift monotonically whereas stochastic Langevin noise can partially mix away off-manifold drift.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `crowd`, `smooth`, `jitter`, `match`, `drift`
- **Question & purpose:** Can a completely deterministic path produce the exact same distribution of results as a random jittery walk?
- **Plain answer:** A random walk spreads a crowd outward with jitter while a pull pulls it inward. Replacing that jitter with an exact extra smooth push keeps the crowd shape an exact match at every instant. Smooth paths take fewer steps, while extra jitter can help wash out small steering drift.
- **Answer-changing condition:** If your steering guide has noticeable errors, pure smooth paths carry every mistake forward, while mild jitter can help shake samples back toward the crowd.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Stirring cream into coffee smoothly versus shaking the cup: different particle paths can still reach the same blended concentration.
- **What the analogy does NOT preserve:** Physical coffee mixing is irreversible without external energy, whereas the probability-flow equation is time-reversible once the velocity field is known.
- **Unfamiliar transfer puzzle:** A molecular generator gets faster samples with a deterministic solver but slightly higher structural quality when injecting small noise steps mid-generation. Why does both sharing the same ideal target still produce this difference?
- **Same mechanism:** They share the same exact target distribution only under zero model error; with finite approximation error, noise injection acts as error correction.

### Transfer Rubric

- **Strong:** Explains that both share the exact marginal distribution ideally, while noise injection helps correct accumulated approximation drift at the cost of more solver steps.
- **Partial:** Notes that deterministic is faster and noisy is higher quality without explaining why they share the same ideal marginals.
- **Misconception:** Thinks deterministic samplers can only generate one single output image.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Fokker-Planck / Continuity equation** | The conservation law showing how a crowd's density evolves under smooth drift plus random diffusion. |
| **Probability-flow ODE** | The deterministic smooth trajectory that matches every time-slice snapshot of the noisy diffusion process. |

### Evidence Boundaries

- **Boundaries:** Exact equivalence holds for the true marginal score; approximate neural scores behave differently under ODE vs SDE discretization.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/sec04_conditional_vs_marginal.txt: Continuity equation, Fokker-Planck, and ODE-SDE conversion
