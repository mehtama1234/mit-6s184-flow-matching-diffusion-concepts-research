#!/usr/bin/env python3
"""Zero-GPU Lab 04: Classifier-Free Guidance Diversity vs Alignment Tradeoff."""
from __future__ import annotations

import random


def simulate() -> dict:
    # Unconditional N(0, 1.5^2), conditional N(2.0, 1.0^2)
    # Guided score = s_uncond + w * (s_cond - s_uncond)
    # Resulting guided Gaussian has precision = (1-w)/1.5^2 + w/1.0^2, shifted mean
    rng = random.Random(33)
    n_samples = 600
    steps = 40
    dt = 0.05

    def sample_cfg(w: float) -> tuple[float, float]:
        xs = [rng.gauss(0.0, 1.5) for _ in range(n_samples)]
        for _ in range(steps):
            for i in range(n_samples):
                x = xs[i]
                s_uncond = -x / (1.5 ** 2)
                s_cond = -(x - 2.0) / (1.0 ** 2)
                s_cfg = s_uncond + w * (s_cond - s_uncond)
                xs[i] = x + s_cfg * dt + (2.0 * dt) ** 0.5 * rng.gauss(0.0, 1.0)
        mean = sum(xs) / n_samples
        std = (sum((v - mean) ** 2 for v in xs) / n_samples) ** 0.5
        return round(mean, 4), round(std, 4)

    mean_w1, std_w1 = sample_cfg(1.0)
    mean_w3, std_w3 = sample_cfg(3.0)
    mean_w8, std_w8 = sample_cfg(8.0)

    # Higher guidance shrinks diversity (std) and pushes mean past the true conditional mode (2.0)
    passed = std_w1 > std_w3 > std_w8 and mean_w8 > mean_w3 > mean_w1

    return {
        "lab_id": "lab04_classifier_free_guidance_tradeoff",
        "topic": "Classifier-Free Guidance Tradeoff",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "w1_mean": mean_w1,
            "w1_diversity_std": std_w1,
            "w3_mean": mean_w3,
            "w3_diversity_std": std_w3,
            "w8_mean_overshoot": mean_w8,
            "w8_diversity_std": std_w8,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
