# Deep Survey: Straight Paths vs Curved Trajectories

> **Repository:** `mit-6s184-flow-matching-diffusion-concepts-research`  
> **Topic Slug:** `straight-paths-vs-curved-trajectories`  
> **Primary Local Sources:**  
> - `raw-material/sources/sec01_ode_sde_foundations.txt` (`sha256: c0450335d8de37e2abc2ef5238f1195bd044e4e6386260c5795d151236ef2851`, `selected_sections_read`)  
> - `analysis/why-ladder/straight-paths-vs-curved-trajectories.json`  

## 1. Core Question & First-Principles Mechanism
Why can one generator draw a sharp sample in 10 steps while another needs 100 steps?

The MIT 6.S184 lecture notes (`raw-material/sources/sec01_ode_sde_foundations.txt`, Section 2.1, lines 241–283) and local synthesis (`analysis/why-ladder/straight-paths-vs-curved-trajectories.json`) explain **ODE Discretization & Path Curvature**:
- **What changed:** Linear / optimal-transport interpolation paths keep conditional velocities nearly constant across $t \in [0, 1]$ instead of following curved variance-preserving noise schedules.
- **Why it helps:** Numerical ODE samplers such as Euler's method ($X_{t+h} = X_t + h u_t(X_t)$ with $h = 1/n$) and Heun's predictor-corrector method follow the local tangent at each step. When velocity changes very little along the trajectory, coarse step sizes $h$ stay close to the true solution instead of drifting off at tight bends.
- **Fundamental limit (`waiting_or_movement`):** Every numerical integration step requires a full neural network forward pass $u_t^\theta(X_t)$, so high-curvature paths force many small steps and high inference latency.

## 2. Course Anchor & Evidence Boundaries
- **Course anchor:** MIT 6.S184 (2026), *Section 2.1: Flow Models — Simulating an ODE & Algorithm 1* (`raw-material/sources/sec01_ode_sde_foundations.txt`, lines 241–283).
- **Scope & boundaries:** Covers deterministic ODE step-size tradeoffs; stochastic SDE samplers (Euler-Maruyama, lines 384–395) add diffusion noise-correction tradeoffs not captured by pure ODE curvature alone.
- **Disproof condition:** Where marginal paths cross at the same $(x, t)$—as in symmetric bimodal targets—the averaged marginal velocity bends sharply at the crossing, so a single coarse Euler step still incurs discretization error.
