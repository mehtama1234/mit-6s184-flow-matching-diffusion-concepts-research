# Deterministic Flows Match Random-Noise Samplers at Every Time Step While Trading Speed for Error Correction

> **Repository:** `mit-6s184-flow-matching-diffusion-concepts-research`  
> **Topic Slug:** `ode-sde-marginal-equivalence`  
> **review_status:** `draft_awaiting_meaning_review`  
> **claims_allowed:** `false`  
> **Primary Local Sources:**  
> - `raw-material/sources/sec03_score_matching_diffusion.txt` (`sha256: b42f23eb91490096c4df45ec17371cfd0d34b00faa8f252709a563104fd7b4f4`, `selected_sections_read`, Page 29 Theorem 19 Fokker-Planck Equation)  
> - `raw-material/sources/sec06_architectures_sampling.txt` (`sha256: 49ec017936adcccacbb0db9834cc6e26f3fad94f55a9ea3197ab72753baefdc6`, `selected_sections_read`)  
> - `analysis/why-ladder/ode-sde-marginal-equivalence.json`  
> - `labs/lab03_ode_sde_marginal_equivalence.py` (`data/exports/lab-verification-results.json`)  

## 1. Core Question & First-Principles Mechanism

Why can a completely deterministic ordinary differential equation (ODE) produce the exact same probability distribution at every time `t` as a noisy random-walk differential equation (SDE), yet behave differently when the learned score has errors?

The MIT 6.S184 lecture notes (`raw-material/sources/sec03_score_matching_diffusion.txt`, Theorem 19 *Fokker-Planck Equation*, Page 29) and local synthesis (`analysis/why-ladder/ode-sde-marginal-equivalence.json`) prove this equivalence:
- **What changed:** Converting an SDE `dX_t = u_t(X_t) dt + sigma_t dW_t` into the **probability-flow ODE** subtracts `(sigma_t^2 / 2) nabla log p_t(x)` from the drift.
- **Why it helps:** By the Fokker-Planck equation `partial_t p_t = -div(p_t u_t) + (sigma_t^2 / 2) Delta p_t`, replacing the Laplacian diffusion term with its equivalent score-weighted drift leaves `partial_t p_t(x)` unchanged, so both samplers share identical marginal distributions `p_t` at every `t`.
- **Fundamental limit (`feedback_or_delay`):** Deterministic ODEs allow fast few-step solvers and exact likelihoods, whereas random-noise SDEs trade more steps for noise-driven error correction when the learned score has approximation bias.

## 2. Deterministic Verification Evidence (`labs/lab03_ode_sde_marginal_equivalence.py`)

In `labs/lab03_ode_sde_marginal_equivalence.py` (`data/exports/lab-verification-results.json`), the exact variance at `t = 1` is `1.406`, matched closely by both the ideal ODE (`1.3822`) and ideal SDE (`1.5225`). When systematic score approximation bias is injected, however, the deterministic ODE drifts monotonically (`ode_biased_mean_drift: -0.4047`) while the random-noise SDE mixes away part of the drift (`sde_biased_mean_drift: 0.1378`).

## 3. Course Anchor & Evidence Boundaries

- **Course anchor:** MIT 6.S184 (2026), Section 4.2 *Sampling with SDEs*, Theorem 19 (`raw-material/sources/sec03_score_matching_diffusion.txt`), and Section B proof (`raw-material/sources/sec06_architectures_sampling.txt`).
- **Scope & boundaries:** Exact marginal equivalence holds for the true marginal score `nabla log p_t`; approximate neural scores accumulate drift monotonically under deterministic ODEs, while SDE noise can partially wash out off-manifold drift.
- **Disproof condition:** Under systematic score approximation error, deterministic ODE samples drift monotonically off-manifold whereas random-noise Langevin steps partially mix away the error.
