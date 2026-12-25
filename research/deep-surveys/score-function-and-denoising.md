# Predicting Added Gaussian Noise Cancels the Intractable Normalizing Constant

> **Repository:** `mit-6s184-flow-matching-diffusion-concepts-research`  
> **Topic Slug:** `score-function-and-denoising`  
> **review_status:** `draft_awaiting_meaning_review`  
> **claims_allowed:** `false`  
> **Primary Local Sources:**  
> - `raw-material/sources/sec03_score_matching_diffusion.txt` (`sha256: b42f23eb91490096c4df45ec17371cfd0d34b00faa8f252709a563104fd7b4f4`, `selected_sections_read`)  
> - `analysis/why-ladder/score-function-and-denoising.json`  
> - `labs/lab02_score_function_and_denoising.py` (`data/exports/lab-verification-results.json`)  

## 1. Core Question & First-Principles Mechanism

Why can a model learn which direction moves a noisy image toward real data without ever computing the normalizing constant of the probability density?

The MIT 6.S184 lecture notes (`raw-material/sources/sec03_score_matching_diffusion.txt`) and local synthesis (`analysis/why-ladder/score-function-and-denoising.json`) explain this via **denoising score matching**:
- **What changed:** Rather than estimating `p_t(x)` directly, denoising score matching trains a neural network to predict the Gaussian noise added to a clean sample.
- **Why it helps:** Under Gaussian corruption, the optimal denoiser error is strictly proportional to the score `nabla_x log p_t(x)` (Tweedie's formula), which points uphill toward denser data regions while canceling out the intractable normalizing constant `Z`.
- **Fundamental limit (`information`):** Direct likelihood models fail when the normalizing integral over all pixel combinations cannot be computed; the score gradient eliminates `Z` completely.

## 2. Deterministic Verification Evidence (`labs/lab02_score_function_and_denoising.py`)

In `labs/lab02_score_function_and_denoising.py` (`data/exports/lab-verification-results.json`), for clean `x ~ N(3, 1)` and noisy observation `y = x + eps` with `eps ~ N(0, 1)`, at `probe_point_y = 5.0` the exact log-density score `d/dy log p(y) = -(y - 3)/2 = -1.0` matches the Tweedie denoiser pull `(E[x|y] - y)/sigma^2 = -1.0` with `max_identity_gap: 0.0`.

## 3. Course Anchor & Evidence Boundaries

- **Course anchor:** MIT 6.S184 (2026), Score Matching & Diffusion (`raw-material/sources/sec03_score_matching_diffusion.txt`).
- **Scope & boundaries:** Applies to smooth Gaussian corruption rules; discrete state spaces require Continuous-Time Markov Chain (CTMC) rate matrices (`sec05_guidance_cfg.txt`, Section 7.1), and far from training data in empty space the score estimate can be unreliable.
- **Disproof condition:** If the corruption rule is non-smooth or lacks support where clean data lives, predicting added noise no longer equals the smooth uphill log-density direction.
