# Why Amplifying the Prompt Difference Sharpens Alignment While Shrinking Diversity

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:mit6s184-classifier-free-guidance`
- **Kind:** `course_lecture`
- **Source:** `raw-material/sources/sec05_guidance_cfg.txt`
- **SHA-256:** `d889f7bcde3399ab0c3ab82fc2d07b177f7837538678f5cdcf0d70a9b5654453`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Classifier-free guidance extrapolates beyond the prompted velocity by adding w times the difference between the prompted velocity and the unprompted velocity.
2. **Why it helps:** Boosting the prompt-specific direction steers samples sharply toward high-probability prototypes of the requested label without training a separate noisy-image classifier.
3. **Why that matters (`boundary_constraint` limit):** Sharpening the conditional density trades away tail diversity and can push samples into over-saturated artifacts when guidance weight w is pushed too high.
4. **Simple picture:** Turning up the contrast knob on a photo makes the main subject pop crisply, but cranking it too high blows out subtle shadows and makes every photo look identical.
5. **Disproof test:** Increasing guidance weight w past a moderate range lowers variety across samples and introduces color saturation artifacts instead of improving realism.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `prompt`, `push`, `sharp`, `variety`, `limit`
- **Question & purpose:** Why does pushing a generator harder to follow your prompt make outputs cleaner at first, then weirdly repetitive?
- **Plain answer:** Comparing the prompted direction against the plain unprompted direction isolates what makes your prompt special. Giving that special difference an extra push steers away from blurry hybrids toward sharp examples. Pushing past a sweet-spot limit collapses variety so every output looks like the same exaggerated stereotype.
- **Answer-changing condition:** If you need broad variety across rare styles rather than one textbook prototype, a high push works against you.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Asking an illustrator to make a drawing 'even more clearly a golden retriever' until every single sketch looks like the exact same sunlit studio dog.
- **What the analogy does NOT preserve:** An illustrator understands meaning consciously, whereas guidance blindly extrapolates a linear vector difference that may not even correspond to a valid probability distribution.
- **Unfamiliar transfer puzzle:** A music generator trained with prompt dropout produces bland tracks at guidance weight 1, crisp genre tracks at weight 4, and harsh clipping loops at weight 15. Explain the three regimes.
- **Same mechanism:** Linear extrapolation of the conditional-unconditional gap sharpens modes at moderate weight and overshoots valid data boundaries at extreme weight.

### Transfer Rubric

- **Strong:** Identifies weight 1 as broad/unsharpened conditional sampling, weight 4 as mode-sharpening toward clear genre prototypes, and weight 15 as diversity collapse and boundary overshoot.
- **Partial:** Says weight 15 is too strong without explaining the diversity-vs-fidelity tradeoff.
- **Misconception:** Assumes higher guidance weight always strictly improves sample fidelity.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Classifier-Free Guidance (CFG)** | Extrapolating the difference between prompted and unprompted velocity fields to sharpen prompt adherence. |
| **Fidelity-diversity tradeoff** | The unavoidable tension between crisp typical prototypes and wide coverage of all plausible outputs. |

### Evidence Boundaries

- **Boundaries:** Covers CFG derivation and behavior from MIT 6.S184 2026 notes; exact optimal guidance weight varies by dataset and schedule.
- **Verification script:** `none`
- **Source spans:**
  - raw-material/sources/sec05_guidance_cfg.txt: Guided generation and Classifier-Free Guidance
