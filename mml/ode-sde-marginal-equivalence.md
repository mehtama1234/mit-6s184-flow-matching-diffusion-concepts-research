# Why Deterministic Flows and Noisy Reverse Diffusion Share the Same Marginal Snapshots

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** crowd, smooth, jitter, match, drift

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Can a completely deterministic path produce the exact same distribution of results as a random jittery walk?

A random walk spreads a crowd outward with jitter while a guide pulls it inward. Replacing that jitter with an exact extra smooth push keeps the crowd shape an exact match at every instant. Smooth paths take fewer steps, while extra jitter helps wash out small steering drift when the guide has errors.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Converting a forward-reverse SDE into the probability-flow ODE subtracts half the score-weighted diffusion term from the drift.
2. **Why it helps:** Both the noisy random-walk sampler and the deterministic ODE produce the exact same probability distribution at every time t, letting practitioners trade fast deterministic sampling against noise-forgiving stochastic sampling.
3. **Why that matters:** Deterministic flows allow exact likelihoods and fast few-step solvers, while adding noise during sampling helps wash out small model errors accumulated along the way.
4. **Simple picture:** Two crowds crossing a plaza—one walking in smooth straight lanes, the other jittering randomly—yet an aerial photo taken at any second shows the exact same crowd density.
5. **What would disprove it:** If the learned score has systematic bias, the deterministic ODE accumulates that drift monotonically whereas stochastic Langevin noise can partially mix away off-manifold drift.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Stirring cream into coffee smoothly versus shaking the cup: different particle paths can still reach the same blended concentration.
- **Where the analogy breaks:** Physical coffee mixing is irreversible without external energy, whereas the probability-flow equation is time-reversible once the velocity field is known.
- **Boundary / counterexample:** Exact equivalence holds for the true marginal score; approximate neural scores accumulate drift monotonically under deterministic ODEs.
- **Transfer puzzle:** A molecular generator gets faster samples with a deterministic solver but higher structural quality when injecting small noise steps mid-generation. *Why do both produce different quality despite sharing the same ideal target distribution?*
  - *Strong answer:* Explains that both share the exact marginal distribution ideally, while noise injection helps correct accumulated approximation drift at the cost of more solver steps.
  - *Common misconception:* Thinks deterministic samplers can only generate one single output image.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Fokker-Planck equation** (the conservation rule showing how a crowd evolves under smooth push plus random jitter), **Probability-flow ODE** (the smooth deterministic path whose crowd snapshots match the jittery SDE at every instant)
- **Source:** `raw-material/sources/sec03_score_matching_diffusion.txt` (SHA-256: `b42f23eb91490096…`)
- **What proof does not establish:** Exact equivalence holds for the true marginal score (Theorem 19, Page 29); approximate neural scores behave differently under ODE vs SDE discretization.
