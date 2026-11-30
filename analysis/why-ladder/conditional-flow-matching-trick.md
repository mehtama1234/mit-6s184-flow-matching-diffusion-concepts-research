# Why Matching Simple Pairwise Paths Recovers the Exact Global Flow Field

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit6s184-conditional-flow-matching`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/sec02_flow_matching_vector_fields.txt`
- **SHA-256:** `b2154ea76e2e419fb265c48f39b001eff5492251b7dea3036e7bea4b13927945`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Conditional flow matching regresses a velocity network onto straight pairwise velocities between one noise sample and one data sample instead of computing the intractable marginal velocity.
2. **Why it helps:** Because squared-error regression averages over all paths passing through a point, the minimizer of the simple per-example loss equals the exact marginal velocity field.
3. **Why that matters (`information` limit):** Computing the true marginal velocity directly requires integrating over the entire unknown data distribution at every training step.
4. **Simple picture:** Finding the average wind direction at an intersection by logging one cyclist at a time instead of measuring every cyclist in the entire city simultaneously.
5. **Disproof test:** If you replace squared error with a non-Bregman loss whose minimizer is not the conditional mean, regressing on single-pair velocities no longer yields the marginal transport field.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `trip`, `corner`, `average`, `speed`, `guess`
- **Question & purpose:** How can you learn the right traffic speed at every street corner when you only see one trip at a time?
- **Plain answer:** Finding the exact average traffic speed at a corner normally requires knowing every trip across the whole city at once. Instead, train your guess to match the speed of one random trip at a time using squared error. Over many trips, the best squared-error guess automatically lands on the exact city-wide average.
- **Answer-changing condition:** If you switch from squared error to a score that rewards matching only the single fastest trip, the learned speed no longer matches the true average.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Estimating the average rainfall on each day of the year by recording one storm at a time and minimizing squared prediction error.
- **What the analogy does NOT preserve:** Daily rainfall has no transport constraint, whereas the learned velocity field must also preserve total probability mass as points move from start to finish.
- **Unfamiliar transfer puzzle:** A drone traffic planner wants the average safe heading at every GPS tile from millions of individual flight logs without building a giant global density table. What training loss guarantees recovering the exact average heading?
- **Same mechanism:** Squared-error regression on individual conditional velocities recovers the exact marginal conditional expectation.

### Transfer Rubric

- **Strong:** Recommends squared-error regression against individual flight-log headings because its minimizer is the exact conditional mean at each tile.
- **Partial:** Suggests training on individual logs without identifying squared error as the condition that yields the exact mean.
- **Misconception:** Thinks averaging must be computed explicitly over all logs before training can start.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Conditional Flow Matching (CFM)** | Training a velocity field against simple single-sample noise-to-data paths using squared error. |
| **Marginal vector field** | The true average transport velocity across all data points passing through a location at time t. |

### Evidence Boundaries

- **Boundaries:** Proves exact gradient equivalence in expectation from MIT 6.S184 2026 notes; finite batch variance still affects training speed.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/sec02_flow_matching_vector_fields.txt: Flow Matching and Conditional Flow Matching equivalence
