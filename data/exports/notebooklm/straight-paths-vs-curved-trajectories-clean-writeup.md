# Why Straighter Transport Paths Need Far Fewer Sampling Steps — Clean Companion Writeup

> **Domain:** `mit-6s184-flow-matching-diffusion-concepts-research` · **Fundamental Limit:** `waiting_or_movement` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can one generator draw a sharp image in 10 steps while another needs 100 steps?

Every step moves forward in the direction your compass points right now. On a road full of sharp bends, taking a big step makes you drift off the track, so you must take many tiny steps. Designing a straight road keeps direction nearly constant so a few big steps land right on target.

## 2. 5-Rung Why-Ladder
1. **What changed:** Linear interpolation (optimal-transport conditional paths) replaces curved variance-preserving noise schedules with nearly straight constant-velocity trajectories.
2. **Why it helps:** When velocity changes very little along a trajectory, coarse numerical solver steps stay close to the true path instead of drifting off at tight bends.
3. **Why that matters:** Every extra numerical integration step requires a full neural network forward pass, so curved paths force high inference latency.
4. **Simple picture:** Driving down a straight highway lets you glance at the wheel every few seconds, whereas a switchback mountain road forces tiny slow turns every meter.
5. **What would disprove it:** If two marginal paths cross at the same time and place, their averaged velocity still bends at the crossing, so a single coarse Euler step still incurs discretization error.

## 3. Analogy & Where It Breaks
- **Familiar example:** Sailing straight across a calm bay with one compass bearing versus tacking back and forth through a winding river.
- **Where it breaks:** A river's bends are fixed by terrain, whereas generative transport paths can be redesigned during training by changing how noise and data are paired.

## 4. Active-Recall Transfer Check
- **Scenario:** A physics simulator takes 1,000 tiny time steps per second when a spring oscillates wildly, while a smooth gliding block needs only 10 steps.
- **Question:** *Why does the oscillating spring force 100x more solver steps than the gliding block?*
- **Strong answer:** Links step count to path curvature: low curvature keeps local velocity accurate over large steps, whereas rapid direction changes cause large Euler drift unless steps are tiny.
- **Common misconception:** Thinks fewer steps always give identical accuracy regardless of trajectory bend.
