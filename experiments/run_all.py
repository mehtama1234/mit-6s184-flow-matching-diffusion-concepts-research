#!/usr/bin/env python3
"""Zero-GPU deterministic verification lab for MIT 6.S184 Flow Matching & Diffusion."""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results" / "summary.json"


def exp_straight_vs_curved_euler() -> dict:
    # Compare 1D Euler error over 5 steps: straight path x(t)=t vs curved path x(t)=sin(pi/2 * t)
    def euler_err(vel_fn, true_end, steps):
        x = 0.0
        dt = 1.0 / steps
        for k in range(steps):
            t = k * dt
            x += dt * vel_fn(t)
        return abs(x - true_end)

    err_straight = euler_err(lambda t: 1.0, 1.0, 5)
    err_curved_5 = euler_err(lambda t: (math.pi / 2) * math.cos(math.pi * t / 2), 1.0, 5)
    err_curved_50 = euler_err(lambda t: (math.pi / 2) * math.cos(math.pi * t / 2), 1.0, 50)
    return {
        "id": "straight_vs_curved_euler",
        "title": "Experiment 1: Straight Path (5 Steps) vs Curved Path Euler Drift",
        "limit": "waiting_or_movement",
        "finding": f"A straight constant-velocity path has {err_straight:.4f} error in 5 Euler steps, while a curved schedule incurs {err_curved_5:.4f} error at 5 steps and needs 50 steps to reach {err_curved_50:.4f}.",
        "chart_title": "Endpoint Discretization Error (lower is better)",
        "bars": [
            {"label": "Curved path (5 Euler steps)", "value": round(err_curved_5, 4), "display": f"err = {err_curved_5:.4f}", "highlight": False},
            {"label": "Curved path (50 Euler steps)", "value": round(err_curved_50, 4), "display": f"err = {err_curved_50:.4f}", "highlight": False},
            {"label": "Straight OT path (5 steps)", "value": max(0.0005, round(err_straight, 4)), "display": f"err = {err_straight:.4f}", "highlight": True},
        ],
    }


def exp_cfm_unbiased_mean() -> dict:
    # Two modes x1 = -2 and x1 = +2, starting from x0 ~ N(0,1). At t=0.5, x=0, exact marginal v = 0.
    # Verify conditional MSE regression on pairs recovers exact marginal velocity.
    rng = random.Random(7)
    pairs = [(rng.gauss(0, 1), -2.0 if rng.random() < 0.3 else 2.0) for _ in range(4000)]
    true_marginal_v = -2.0 * 0.3 + 2.0 * 0.7  # E[x1 - x0] = E[x1] = 0.8
    # Empirical MSE minimizer over constant velocity v: mean(x1 - x0)
    cfm_est = sum(x1 - x0 for x0, x1 in pairs) / len(pairs)
    err = abs(cfm_est - true_marginal_v)
    return {
        "id": "cfm_unbiased_mean",
        "title": "Experiment 2: Single-Pair CFM Regression Recovers Marginal Velocity",
        "limit": "information",
        "finding": f"Regressing on 4,000 individual noise-to-data pairs estimates v={cfm_est:.3f} vs exact marginal velocity {true_marginal_v:.3f} (error {err:.3f}).",
        "chart_title": "Learned Conditional Flow vs Exact Marginal Velocity",
        "bars": [
            {"label": "Exact marginal velocity", "value": round(true_marginal_v, 3), "display": f"v = {true_marginal_v:.3f}", "highlight": True},
            {"label": "CFM pairwise regression", "value": round(cfm_est, 3), "display": f"v = {cfm_est:.3f}", "highlight": True},
        ],
    }


def exp_tweedie_score_denoising() -> dict:
    # Clean x ~ N(3, 1), noisy y = x + eps, eps ~ N(0, 1). True score d/dy log p(y) = -(y-3)/2.
    # Optimal denoiser E[x|y] = (y + 3)/2 => (E[x|y] - y)/sigma^2 = (3 - y)/2 = exact score!
    y = 5.0
    true_score = -(y - 3.0) / 2.0
    tweedie_score = ((y + 3.0) / 2.0 - y) / 1.0
    return {
        "id": "tweedie_score_denoising",
        "title": "Experiment 3: Optimal Denoiser Direction Matches Exact Log-Density Score",
        "limit": "information",
        "finding": f"At noisy point y={y}, exact score is {true_score:.3f} and Tweedie denoiser pull (E[x|y]-y)/sigma^2 is {tweedie_score:.3f} (exact identity).",
        "chart_title": "Magnitude of Uphill Pull Toward Clean Mode at y=5.0",
        "bars": [
            {"label": "Exact log-density score |s(y)|", "value": abs(true_score), "display": f"s(y) = {true_score:.3f}", "highlight": True},
            {"label": "Denoiser pull |(E[x|y]-y)/s^2|", "value": abs(tweedie_score), "display": f"pull = {tweedie_score:.3f}", "highlight": True},
        ],
    }


def main() -> int:
    results = {"experiments": [exp_straight_vs_curved_euler(), exp_cfm_unbiased_mean(), exp_tweedie_score_denoising()]}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(results['experiments'])} MIT 6.S184 lab results -> {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
