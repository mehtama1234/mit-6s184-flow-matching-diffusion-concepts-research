# Individual Pairwise Paths Recover the Exact Marginal Flow Without Summing Over All Data

> **Repository:** `mit-6s184-flow-matching-diffusion-concepts-research`  
> **Topic Slug:** `conditional-flow-matching-trick`  
> **review_status:** `draft_awaiting_meaning_review`  
> **claims_allowed:** `false`  
> **Primary Local Sources:**  
> - `raw-material/sources/sec02_flow_matching_vector_fields.txt` (`sha256: b2154ea76e2e419fb265c48f39b001eff5492251b7dea3036e7bea4b13927945`, `selected_sections_read`)  
> - `analysis/why-ladder/conditional-flow-matching-trick.json`  
> - `labs/lab01_conditional_flow_matching_trick.py` (`data/exports/lab-verification-results.json`)  

## 1. Core Question & First-Principles Mechanism

Why can a generative model learn the exact average velocity field at every point `(x, t)` when training only ever shows it one random noise-to-data pair `(x_0, z)` at a time?

The MIT 6.S184 lecture notes (`raw-material/sources/sec02_flow_matching_vector_fields.txt`, Section 3.1) and local synthesis (`analysis/why-ladder/conditional-flow-matching-trick.json`) explain this via **Conditional Flow Matching (CFM)**:
- **What changed:** Instead of fitting a model to the intractable marginal velocity field `u_t(x)`, CFM fits a velocity network to simple conditional velocities `u_t(x | z)` along straight pairwise paths between one noise sample and one data point `z ~ p_data`.
- **Why it helps:** Because squared-error regression averages over all conditional paths passing through `(x, t)`, the unique minimizer (and exact gradient in expectation) of the per-example CFM loss equals the exact marginal velocity field `u_t(x)`.
- **Fundamental limit (`information`):** Computing `u_t(x)` directly requires integrating over the unknown data distribution `p_data(z)` at every training step; CFM bypasses that integral without bias.

## 2. Deterministic Verification Evidence (`labs/lab01_conditional_flow_matching_trick.py`)

In `labs/lab01_conditional_flow_matching_trick.py` (`data/exports/lab-verification-results.json`), 20,000 individual noise-to-data pairs `(x_0, x_1)` are drawn from `x_0 ~ N(0, 1)` and a two-peak data distribution (`-2` with probability `0.3`, `+2` with probability `0.7`, true marginal mean `0.800`). Minimizing squared error over individual pairs `x_1 - x_0` yields `0.8167` (`absolute_error: 0.0167`), matching the exact marginal velocity within sampling variance.

## 3. Course Anchor & Evidence Boundaries

- **Course anchor:** MIT 6.S184 (2026), Section 3.1 *Conditional and Marginal Probability Path* (`raw-material/sources/sec02_flow_matching_vector_fields.txt`).
- **Scope & boundaries:** Proves exact gradient equivalence in expectation under squared-error loss; finite mini-batch variance still affects optimization speed, and losses whose minimizer is not the conditional mean do not recover the marginal velocity field.
- **Disproof condition:** Replacing squared error with a loss whose minimizer is not the conditional mean (for example, absolute error on an asymmetric target) breaks the equivalence to the marginal transport field.
