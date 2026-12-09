# Why Amplifying the Prompt Difference Sharpens Alignment While Shrinking Diversity — Clean Companion Writeup

> **Domain:** `mit-6s184-flow-matching-diffusion-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does pushing a generator harder to follow your prompt make outputs cleaner at first, then weirdly repetitive?

Comparing the prompted direction against the plain unprompted direction isolates what makes your prompt special. Giving that special difference an extra push steers away from blurry hybrids toward sharp examples. Pushing past a sweet-spot limit collapses variety so every output looks like the same exaggerated stereotype.

## 2. 5-Rung Why-Ladder
1. **What changed:** Classifier-free guidance extrapolates beyond the prompted velocity by adding w times the difference between the prompted velocity and the unprompted velocity.
2. **Why it helps:** Boosting the prompt-specific direction steers samples sharply toward high-probability prototypes of the requested label without training a separate noisy-image classifier.
3. **Why that matters:** Sharpening the conditional density trades away tail diversity and can push samples into over-saturated artifacts when guidance weight w is pushed too high.
4. **Simple picture:** Turning up the contrast knob on a photo makes the main subject pop crisply, but cranking it too high blows out subtle shadows and makes every photo look identical.
5. **What would disprove it:** Increasing guidance weight w past a moderate range lowers variety across samples and introduces color saturation artifacts instead of improving realism.

## 3. Analogy & Where It Breaks
- **Familiar example:** Asking an illustrator to make a drawing 'even more clearly a golden retriever' until every single sketch looks like the exact same sunlit studio dog.
- **Where it breaks:** An illustrator understands meaning consciously, whereas guidance blindly extrapolates a linear vector difference that may not even correspond to a valid probability distribution.

## 4. Active-Recall Transfer Check
- **Scenario:** A music generator trained with prompt dropout produces bland tracks at guidance weight 1, crisp genre tracks at weight 4, and harsh clipping loops at weight 15.
- **Question:** *Explain the three regimes using the fidelity-diversity tradeoff.*
- **Strong answer:** Identifies weight 1 as broad unsharpened conditional sampling, weight 4 as mode-sharpening toward clear genre prototypes, and weight 15 as diversity collapse and boundary overshoot.
- **Common misconception:** Assumes higher guidance weight always strictly improves sample fidelity.
