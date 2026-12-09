# Deep Survey: ODE and SDE Marginal Equivalence

> **Repository:** `mit-6s184-flow-matching-diffusion-concepts-research`  
> **Topic Slug:** `ode-sde-marginal-equivalence`  
> **Primary Local Sources:**  
> - `raw-material/sources/sec03_score_matching_diffusion.txt` (`sha256: b42f23eb91490096c4df45ec17371cfd0d34b00faa8f252709a563104fd7b4f4`, `selected_sections_read`, Page 29 Theorem 19 Fokker-Planck Equation)  
> - `raw-material/sources/sec06_architectures_sampling.txt` (`sha256: 49ec017936adcccacbb0db9834cc6e26f3fad94f55a9ea3197ab72753baefdc6`, `selected_sections_read`)  
> - `analysis/why-ladder/ode-sde-marginal-equivalence.json`  

## 1. Core Question & First-Principles Mechanism
Can a completely deterministic ODE trajectory produce the exact same probability distribution at every time `t` as a noisy stochastic differential equation (SDE)?

The MIT 6.S184 lecture notes (`raw-material/sources/sec03_score_matching_diffusion.txt`, Theorem 19 *Fokker-Planck Equation*, Page 29) and local synthesis (`analysis/why-ladder/ode-sde-marginal-equivalence.json`) prove this equivalence:
- **What changed:** Converting an SDE `dX_t = u_t(X_t) dt + sigma_t dW_t` into the **probability-flow ODE** subtracts `(sigma_t^2 / 2) nabla log p_t(x)` from the drift.
- **Why it helps:** By the Fokker-Planck equation `partial_t p_t = -div(p_t u_t) + (sigma_t^2 / 2) Delta p_t`, replacing the Laplacian diffusion term with its equivalent score-weighted drift leaves `partial_t p_t(x)` unchanged, so both samplers share identical marginal distributions `p_t` at every `t`.
- **Fundamental limit (`feedback_or_delay`):** Deterministic ODEs allow fast few-step solvers and exact likelihoods, whereas stochastic SDEs trade more steps for noise-driven error correction when the learned score has approximation bias.

## 2. Course Anchor & Evidence Boundaries
- **Course anchor:** MIT 6.S184 (2026), Section 4.2 *Sampling with SDEs*, Theorem 19 (`raw-material/sources/sec03_score_matching_diffusion.txt`), and Section B proof (`raw-material/sources/sec06_architectures_sampling.txt`).
- **Scope & boundaries:** Exact marginal equivalence holds for the true marginal score `nabla log p_t`; approximate neural scores accumulate drift monotonically under deterministic ODEs, while SDE noise can partially wash out off-manifold drift.
- **Disproof condition:** Under systematic score approximation error, deterministic ODE samples drift monotonically off-manifold whereas stochastic Langevin noise partially mixes away the error.
