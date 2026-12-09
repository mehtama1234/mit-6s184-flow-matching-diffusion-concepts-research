# Why Straighter Transport Paths Need Far Fewer Sampling Steps

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** road, bend, step, straight, drift

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can one generator draw a sharp image in 10 steps while another needs 100 steps?

Every step moves forward in the direction your compass points right now. On a road full of sharp bends, taking a big step makes you drift off the track, so you must take many tiny steps. Designing a straight road keeps direction nearly constant so a few big steps land right on target.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Linear interpolation (optimal-transport conditional paths) replaces curved variance-preserving noise schedules with nearly straight constant-velocity trajectories.
2. **Why it helps:** When velocity changes very little along a trajectory, coarse numerical solver steps stay close to the true path instead of drifting off at tight bends.
3. **Why that matters:** Every extra numerical integration step requires a full neural network forward pass, so curved paths force high inference latency.
4. **Simple picture:** Driving down a straight highway lets you glance at the wheel every few seconds, whereas a switchback mountain road forces tiny slow turns every meter.
5. **What would disprove it:** If two marginal paths cross at the same time and place, their averaged velocity still bends at the crossing, so a single coarse Euler step still incurs discretization error.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Sailing straight across a calm bay with one compass bearing versus tacking back and forth through a winding river.
- **Where the analogy breaks:** A river's bends are fixed by terrain, whereas generative transport paths can be redesigned during training by changing how noise and data are paired.
- **Boundary / counterexample:** Covers deterministic ODE step-size tradeoffs; stochastic SDE samplers add diffusion noise-correction tradeoffs and crossing marginal paths still bend.
- **Transfer puzzle:** A physics simulator takes 1,000 tiny time steps per second when a spring oscillates wildly, while a smooth gliding block needs only 10 steps. *Why does the oscillating spring force 100x more solver steps than the gliding block?*
  - *Strong answer:* Links step count to path curvature: low curvature keeps local velocity accurate over large steps, whereas rapid direction changes cause large Euler drift unless steps are tiny.
  - *Common misconception:* Thinks fewer steps always give identical accuracy regardless of trajectory bend.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Euler discretization error** (the drift accumulated when following a straight tangent step along a curved road), **Optimal-transport conditional path** (linear interpolation x_t = (1 - t) x_0 + t x_1 that minimizes path bend)
- **Source:** `raw-material/sources/sec01_ode_sde_foundations.txt` (SHA-256: `c0450335d8de37e2…`)
- **What proof does not establish:** Covers deterministic ODE simulation and Euler/Heun methods from MIT 6.S184 notes; does not cover SDE score-correction schedules.
