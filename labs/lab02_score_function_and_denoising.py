#!/usr/bin/env python3
"""Zero-GPU Lab 02: Score Function and Tweedie Denoising Equivalence."""
from __future__ import annotations


def simulate() -> dict:
    # Clean x ~ N(3, 1), noisy y = x + eps, eps ~ N(0, 1) -> marginal y ~ N(3, 2)
    # Exact score d/dy log p(y) = -(y - 3) / 2
    # Tweedie formula: (E[x|y] - y) / sigma^2 where E[x|y] = (y + 3) / 2, sigma^2 = 1
    test_points = [1.0, 3.0, 5.0, 7.0]
    max_diff = 0.0
    for y in test_points:
        true_score = -(y - 3.0) / 2.0
        post_mean = (y + 3.0) / 2.0
        tweedie_score = (post_mean - y) / 1.0
        max_diff = max(max_diff, abs(true_score - tweedie_score))

    y_probe = 5.0
    exact_at_5 = round(-(y_probe - 3.0) / 2.0, 4)
    tweedie_at_5 = round(((y_probe + 3.0) / 2.0 - y_probe) / 1.0, 4)
    passed = max_diff < 1e-12

    return {
        "lab_id": "lab02_score_function_and_denoising",
        "topic": "Score Function and Denoising Equivalence",
        "fundamental_limit": "information",
        "metrics": {
            "probe_point_y": y_probe,
            "exact_score_at_y5": exact_at_5,
            "tweedie_pull_at_y5": tweedie_at_5,
            "max_identity_gap": round(max_diff, 8),
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
