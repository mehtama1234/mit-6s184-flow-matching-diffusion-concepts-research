# Deep Survey: Classifier-Free Guidance Tradeoff

> **Repository:** `mit-6s184-flow-matching-diffusion-concepts-research`  
> **Topic Slug:** `classifier-free-guidance-tradeoff`  
> **Primary Local Sources:**  
> - `raw-material/sources/sec03_score_matching_diffusion.txt` (`sha256: b42f23eb91490096c4df45ec17371cfd0d34b00faa8f252709a563104fd7b4f4`, `selected_sections_read`)  
> - `analysis/why-ladder/classifier-free-guidance-tradeoff.json`  

## 1. Core Question & First-Principles Mechanism
Why does amplifying prompt conditioning make generated outputs cleaner at first, then collapse diversity and introduce artifacts at high weights?

The MIT 6.S184 lecture notes (`raw-material/sources/sec03_score_matching_diffusion.txt`) and local synthesis (`analysis/why-ladder/classifier-free-guidance-tradeoff.json`) explain **Classifier-Free Guidance (CFG)**:
- **What changed:** CFG extrapolates beyond the prompted velocity (or score) by adding `w` times the difference between the conditional (prompted) velocity and the unconditional (unprompted) velocity.
- **Why it helps:** Boosting the prompt-specific vector difference steers samples sharply toward high-probability prototypes of the requested label without training a separate noisy-image classifier.
- **Fundamental limit (`boundary_constraint`):** Sharpening the conditional density trades away tail diversity and can push samples outside valid data boundaries into over-saturated artifacts when guidance weight `w` is pushed too high.

## 2. Course Anchor & Evidence Boundaries
- **Course anchor:** MIT 6.S184 (2026), *Classifier-Free Guidance* (`raw-material/sources/sec03_score_matching_diffusion.txt`).
- **Scope & boundaries:** Optimal guidance weight `w` depends on dataset geometry, prompt specificity, and noise schedule; linear extrapolation of score differences may not correspond to a valid normalized probability density.
- **Disproof condition:** Increasing guidance weight `w` past a moderate sweet-spot lowers sample variety (mode collapse) and introduces saturation/clipping artifacts rather than continuing to improve realism.
