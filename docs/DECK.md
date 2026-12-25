# Flow Matching and Diffusion Models Replace Intractable Integrals and Curved Walks With Pairwise Regression and Straight Transport

> **Repository:** `mit-6s184-flow-matching-diffusion-concepts-research`  
> **review_status:** `draft_awaiting_meaning_review` · **claims_allowed:** `false`  
> **Grounded In:** `research/deep-surveys/*.md` · `data/exports/lab-verification-results.json` (6/6 labs PASS)

---

## Slide 1: The Core Puzzle
**Why can a generative model turn pure noise into sharp data in a few steps without ever computing the normalizing constant or summing over the entire dataset?**
- Direct likelihood and marginal velocity integrals are computationally unreachable in high dimensions.
- MIT 6.S184 resolves this across six mechanisms pinned to four fundamental limits: `information`, `feedback_or_delay`, `boundary_constraint`, and `waiting_or_movement`.

---

## Slide 2: Learning Exact Marginal Flows From Single Pairs (`lab01`)
**Why does fitting one noise-to-data pair at a time recover the true marginal velocity?**
- **Mechanism:** Squared-error regression over straight pairwise paths `(x_0, z)` has the exact marginal velocity `u_t(x)` as its unique minimizer (`information` limit bypassed).
- **Lab Proof:** Across `20,000` sample pairs (`true_marginal_velocity = 0.8`), Conditional Flow Matching recovers `0.8167` (`absolute_error = 0.0167`).
- **Disproof Condition:** Non-mean-seeking losses break the equivalence.

---

## Slide 3: Denoising Cancels the Normalizing Constant (`lab02`)
**Why can a model find the uphill direction toward data without knowing `Z`?**
- **Mechanism:** Under Gaussian corruption, Tweedie's formula ties the optimal denoiser error directly to `nabla_x log p_t(x)`, canceling `Z` (`information` limit).
- **Lab Proof:** At `y = 5.0` for `x ~ N(3, 1)` plus unit Gaussian noise, exact score (`-1.0`) equals Tweedie denoiser pull (`-1.0`) with `max_identity_gap = 0.0`.

---

## Slide 4: Deterministic Flows vs. Random-Noise Samplers (`lab03`)
**Why do deterministic ODEs and random-noise SDEs match in theory yet diverge under model error?**
- **Mechanism:** Fokker-Planck equivalence keeps marginal distributions identical for exact scores, but biased neural scores drift monotonically in ODEs while random noise partially mixes error away (`feedback_or_delay`).
- **Lab Proof:** Exact `var_t1 = 1.406` (`ODE 1.3822`, `SDE 1.5225`), whereas biased scores yield `ODE drift = -0.4047` vs. `SDE drift = 0.1378`.

---

## Slide 5: The Guidance Tightrope (`lab04`)
**Why does stronger prompt guidance sharpen samples first and collapse variety later?**
- **Mechanism:** Extrapolating conditional minus unconditional velocity with weight `w` concentrates samples on prototypes until they cross valid data boundaries (`boundary_constraint`).
- **Lab Proof:** Raising `w` from `1 -> 3 -> 8` pushes mean `1.7286 -> 2.7958 -> 3.252` (overshoot) while cutting `diversity_std` from `1.0096 -> 0.7285 -> 0.4679`.

---

## Slide 6: Compressing Space to Cut Iterative Compute (`lab05`)
**Why do modern generators run inside a compact latent grid instead of raw pixels?**
- **Mechanism:** Multi-step sampling multiplies per-step cost; running the generator in a VAE latent space cuts compute while bridging the VAE amortization gap (`waiting_or_movement`).
- **Lab Proof:** Pareto knee at `k = 4` achieves `0.0` semantic MSE at `0.0625` compute ratio (16x cheaper than `k = 16`); compressing to `k = 2` breaks the bottleneck (`0.4267` MSE).

---

## Slide 7: Straight Paths Beat Curved Schedules (`lab06`)
**Why can one sampler finish in 1 step while another needs 200 steps?**
- **Mechanism:** Constant-velocity linear paths eliminate tight bends where coarse Euler steps drift off course (`waiting_or_movement`).
- **Lab Proof:** Straight path achieves `0.0` endpoint error in `1` step; curved path suffers `2.809926` error at `2` steps and needs `200` steps to reach `0.028099`.

---

## Slide 8: Fleet & Evidence Summary
- **6/6 Deep Surveys** rewritten with standalone thesis H1s, Why-openings, plain everyday language, SHA-256 source pins, and `review_status: draft_awaiting_meaning_review` · `claims_allowed: false`.
- **6/6 Zero-GPU Labs** verified via `python3 labs/run_all_labs.py` (`data/exports/lab-verification-results.json`).
