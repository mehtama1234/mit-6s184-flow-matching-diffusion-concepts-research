# Why Straighter Transport Paths Need Far Fewer Sampling Steps

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit6s184-straight-paths-sampling-steps`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/sec01_ode_sde_foundations.txt`
- **SHA-256:** `c0450335d8de37e2abc2ef5238f1195bd044e4e6386260c5795d151236ef2851`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Linear interpolation (rectified/optimal-transport paths) replaces curved variance-preserving noise schedules with nearly straight constant-velocity paths.
2. **Why it helps:** When velocity changes very little along a path, coarse numerical solver steps stay close to the true curve instead of drifting off at tight bends.
3. **Why that matters (`waiting_or_movement` limit):** Every extra numerical integration step requires a full neural network forward pass, so curved paths force high inference latency.
4. **Simple picture:** Driving down a straight highway lets you glance at the wheel every few seconds, whereas a switchback mountain road forces tiny slow turns every meter.
5. **Disproof test:** If two paths cross at the same time and place, their averaged velocity still bends at the crossing, so a single coarse Euler step still incurs discretization error.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `road`, `bend`, `step`, `straight`, `drift`
- **Question & purpose:** Why can one generator draw a sharp image in 10 steps while another needs 100 steps?
- **Plain answer:** Every step moves forward in the direction your compass points right now. On a road full of sharp bends, taking a big step makes you drift off the track, so you must take many tiny steps. Designing a straight road keeps direction nearly constant so a few big steps land right on target.
- **Answer-changing condition:** Where many paths cross each other, the average direction still bends sharply, so taking only one giant step still misses the target.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Sailing straight across a calm bay with one compass bearing versus tacking back and forth through a winding river.
- **What the analogy does NOT preserve:** A river's bends are fixed by terrain, whereas generative transport paths can be redesigned during training by changing how noise and data are paired.
- **Unfamiliar transfer puzzle:** A physics simulator takes 1,000 tiny time steps per second because a spring oscillates wildly, while a smooth gliding block needs only 10 steps. Why?
- **Same mechanism:** Discretization error per step scales with path curvature (second derivative), so straighter paths allow much larger step sizes.

### Transfer Rubric

- **Strong:** Links step count to path curvature: low curvature keeps local slope accurate over large steps, reducing total solver calls.
- **Partial:** Says straighter paths are easier to follow without connecting curvature to numerical step error.
- **Misconception:** Thinks fewer steps always give identical accuracy regardless of path shape.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Euler discretization error** | The drift accumulated when following a straight tangent step along a curved path. |
| **Optimal-transport conditional path** | Linear interpolation x_t = (1-t)x_0 + t x_1 that minimizes path curvature. |

### Evidence Boundaries

- **Boundaries:** Covers deterministic ODE step-size tradeoffs from MIT 6.S184 2026 notes; stochastic SDE samplers add noise-correction tradeoffs.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - raw-material/sources/sec01_ode_sde_foundations.txt: ODE simulation and Euler discretization
