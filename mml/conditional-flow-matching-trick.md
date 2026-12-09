# Why Matching Simple Pairwise Paths Recovers the Exact Global Flow Field

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** trip, corner, average, speed, guess

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can you learn the right traffic speed at every street corner when you only see one trip at a time?

Finding the exact average traffic speed at a corner normally requires knowing every trip across the whole city at once. Instead, train your guess to match the speed of one random trip at a time using squared error. Over many trips, the best squared-error guess automatically lands on the exact city-wide average. If you switch away from squared error, the learned speed no longer matches the true average.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Conditional flow matching regresses a velocity network onto straight pairwise velocities between one noise sample and one data sample instead of computing the intractable marginal velocity.
2. **Why it helps:** Because squared-error regression averages over all paths passing through a point, the minimizer of the simple per-example loss equals the exact marginal velocity field.
3. **Why that matters:** Computing the true marginal velocity directly requires integrating over the entire unknown data distribution at every training step.
4. **Simple picture:** Finding the average wind direction at an intersection by logging one cyclist at a time instead of measuring every cyclist in the entire city simultaneously.
5. **What would disprove it:** If you replace squared error with a non-Bregman loss whose minimizer is not the conditional mean, regressing on single-pair velocities no longer yields the marginal transport field.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Estimating the average rainfall on each day of the year by recording one storm at a time and minimizing squared prediction error.
- **Where the analogy breaks:** Daily rainfall has no transport constraint, whereas the learned velocity field must also preserve total probability mass as points move from start to finish.
- **Boundary / counterexample:** Exact gradient equivalence holds in expectation under squared error; finite mini-batch variance still affects training speed, and non-Bregman losses break the identity.
- **Transfer puzzle:** A drone traffic planner wants the average safe heading at every GPS tile from millions of individual flight logs without building a giant global density table. *What training loss guarantees recovering the exact average heading, and what breaks if you use a worst-case max-error loss instead?*
  - *Strong answer:* Recommends squared-error regression against individual flight-log headings because its minimizer is the exact conditional mean at each tile, whereas max-error does not recover the mean.
  - *Common misconception:* Thinks averaging must be computed explicitly over all logs before training can start.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Conditional Flow Matching (CFM)** (training a velocity guess against one noise-to-data trip at a time using squared error), **Marginal vector field** (the true city-wide average speed at each corner across all trips)
- **Source:** `raw-material/sources/sec02_flow_matching_vector_fields.txt` (SHA-256: `b2154ea76e2e419f…`)
- **What proof does not establish:** Proves exact gradient equivalence in expectation from MIT 6.S184 notes; finite batch variance still affects optimization speed.
