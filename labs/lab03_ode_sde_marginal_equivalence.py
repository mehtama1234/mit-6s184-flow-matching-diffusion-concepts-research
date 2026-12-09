#!/usr/bin/env python3
"""Zero-GPU Lab 03: ODE vs SDE Marginal Equivalence & Bias Sensitivity."""
from __future__ import annotations

import math
import random


def simulate() -> dict:
    # OU process: dX = -X dt + sqrt(2) dW from X_0 ~ N(0, 4) -> stationary N(0, 1).
    # Probability-flow ODE: dX = [-X - score(X)] dt = [-X + X / var(t)] dt.
    rng = random.Random(21)
    n_particles = 1500
    steps = 80
    dt = 1.0 / steps

    def run_sampler(stochastic: bool, score_bias: float) -> tuple[float, float]:
        xs = [rng.gauss(0.0, 2.0) for _ in range(n_particles)]
        for k in range(steps):
            t = k * dt
            # True marginal variance at time t: var(t) = 1 + 3 * exp(-2t)
            var_t = 1.0 + 3.0 * math.exp(-2.0 * t)
            for i in range(n_particles):
                x = xs[i]
                score_est = -x / var_t + score_bias
                if stochastic:
                    # Reverse-style Langevin-corrected drift: -x + 0 * score + sqrt(2)*dW -> keeps N(0, var_t)
                    # Standard OU with score_bias perturbation in drift
                    drift = -x + 0.5 * score_bias
                    xs[i] = x + drift * dt + math.sqrt(2.0 * dt) * rng.gauss(0.0, 1.0)
                else:
                    # Probability-flow ODE: dX = (-X - score) dt = (-X - (-X/var_t + score_bias)) dt
                    # Wait: Fokker-Planck for dX = -X dt + sqrt(2) dW has dX_ode = (-X - (2/2)*score) dt
                    drift = -x - score_est
                    xs[i] = x + drift * dt
        mean = sum(xs) / n_particles
        var = sum((v - mean) ** 2 for v in xs) / n_particles
        return round(mean, 4), round(var, 4)

    _, var_sde_ideal = run_sampler(stochastic=True, score_bias=0.0)
    _, var_ode_ideal = run_sampler(stochastic=False, score_bias=0.0)
    mean_ode_biased, _ = run_sampler(stochastic=False, score_bias=0.5)
    mean_sde_biased, _ = run_sampler(stochastic=True, score_bias=0.5)

    target_var_t1 = round(1.0 + 3.0 * math.exp(-2.0), 4)
    passed = abs(var_sde_ideal - var_ode_ideal) < 0.15 and abs(mean_ode_biased) > abs(mean_sde_biased)

    return {
        "lab_id": "lab03_ode_sde_marginal_equivalence",
        "topic": "ODE and SDE Marginal Equivalence",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "exact_var_t1": target_var_t1,
            "ode_ideal_var": var_ode_ideal,
            "sde_ideal_var": var_sde_ideal,
            "ode_biased_mean_drift": mean_ode_biased,
            "sde_biased_mean_drift": mean_sde_biased,
        },
        "passed": passed,
    }


if __name__ == "__main__":
    print(simulate())
