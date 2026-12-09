#!/usr/bin/env python3
"""Zero-GPU Lab 01: Conditional Flow Matching vs Exact Marginal Velocity."""
from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(7)
    n_pairs = 20000
    pairs = [(rng.gauss(0.0, 1.0), -2.0 if rng.random() < 0.3 else 2.0) for _ in range(n_pairs)]
    true_marginal_v = -2.0 * 0.3 + 2.0 * 0.7  # 0.80
    cfm_est = sum(x1 - x0 for x0, x1 in pairs) / len(pairs)
    abs_err = round(abs(cfm_est - true_marginal_v), 4)
    passed = abs_err < 0.05

    return {
        "lab_id": "lab01_conditional_flow_matching_trick",
        "topic": "Conditional Flow Matching Trick",
        "fundamental_limit": "information",
        "metrics": {
            "sample_pairs": n_pairs,
            "true_marginal_velocity": round(true_marginal_v, 4),
            "cfm_mse_minimizer": round(cfm_est, 4),
            "absolute_error": abs_err,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
