# Amplifying Prompt Guidance Sharpens Prototypes First and Collapses Diversity Past the Data Boundary

> **Repository:** `mit-6s184-flow-matching-diffusion-concepts-research`  
> **Topic Slug:** `classifier-free-guidance-tradeoff`  
> **review_status:** `draft_awaiting_meaning_review`  
> **claims_allowed:** `false`  
> **Primary Local Sources:**  
> - `raw-material/sources/sec03_score_matching_diffusion.txt` (`sha256: b42f23eb91490096c4df45ec17371cfd0d34b00faa8f252709a563104fd7b4f4`, `selected_sections_read`)  
> - `analysis/why-ladder/classifier-free-guidance-tradeoff.json`  
> - `labs/lab04_classifier_free_guidance_tradeoff.py` (`data/exports/lab-verification-results.json`)  

## 1. Core Question & First-Principles Mechanism

Why does amplifying prompt conditioning make generated outputs cleaner at first, then collapse diversity and introduce artifacts at high weights?

The MIT 6.S184 lecture notes (`raw-material/sources/sec03_score_matching_diffusion.txt`) and local synthesis (`analysis/why-ladder/classifier-free-guidance-tradeoff.json`) explain **Classifier-Free Guidance (CFG)**:
- **What changed:** CFG extrapolates beyond the prompted velocity (or score) by adding `w` times the difference between the conditional (prompted) velocity and the unconditional (unprompted) velocity.
- **Why it helps:** Boosting the prompt-specific vector difference steers samples sharply toward high-probability prototypes of the requested label without training a separate noisy-image classifier.
- **Fundamental limit (`boundary_constraint`):** Sharpening the conditional density trades away tail diversity and can push samples outside valid data boundaries into over-saturated artifacts when guidance weight `w` is pushed too high.

## 2. Deterministic Verification Evidence (`labs/lab04_classifier_free_guidance_tradeoff.py`)

In `labs/lab04_classifier_free_guidance_tradeoff.py` (`data/exports/lab-verification-results.json`), raising the guidance weight `w` narrows sample spread while pushing the mean outward:
- At `w = 1`: `w1_mean = 1.7286`, `w1_diversity_std = 1.0096`.
- At `w = 3`: `w3_mean = 2.7958`, `w3_diversity_std = 0.7285`.
- At `w = 8`: `w8_mean_overshoot = 3.252`, `w8_diversity_std = 0.4679` (less than half the initial diversity, with mean overshoot past the target mode).

## 3. Course Anchor & Evidence Boundaries

- **Course anchor:** MIT 6.S184 (2026), *Classifier-Free Guidance* (`raw-material/sources/sec03_score_matching_diffusion.txt`).
- **Scope & boundaries:** Optimal guidance weight `w` depends on dataset geometry, prompt specificity, and noise schedule; linear extrapolation of score differences may not correspond to a valid normalized probability density.
- **Disproof condition:** Increasing guidance weight `w` past a moderate sweet-spot lowers sample variety (mode collapse) and introduces saturation or clipping artifacts rather than continuing to improve realism.
