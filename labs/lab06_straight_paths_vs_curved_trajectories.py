#!/usr/bin/env python3
"""Zero-GPU Lab 06: Straight Paths vs Curved Trajectories & Step-Count Crossover."""
from __future__ import annotations

import math


def _euler_straight(x0: float, y0: float, x1: float, y1: float, n_steps: int) -> tuple[float, float]:
    """Constant-velocity linear path: u(x, y, t) = (x1 - x0, y1 - y0)."""
    h = 1.0 / n_steps
    x, y = x0, y0
    vx, vy = x1 - x0, y1 - y0
    for _ in range(n_steps):
        x += h * vx
        y += h * vy
    return x, y


def _euler_curved(x0: float, y0: float, x1: float, y1: float, n_steps: int) -> tuple[float, float]:
    """Curved path with exact endpoint (x1, y1) at t=1:
    r(t) = (1-t)*p0 + t*p1 + A * sin(pi*t) * perp
    dr/dt = (p1 - p0) + A * pi * cos(pi*t) * perp.
    """
    h = 1.0 / n_steps
    amp = 0.8
    px, py = -(y1 - y0), (x1 - x0)
    x, y = x0, y0
    for i in range(n_steps):
        t = i * h
        vx = (x1 - x0) + amp * math.pi * math.cos(math.pi * t) * px
        vy = (y1 - y0) + amp * math.pi * math.cos(math.pi * t) * py
        x += h * vx
        y += h * vy
    return x, y


def simulate() -> dict:
    x0, y0 = -1.0, 0.0
    x1, y1 = 1.0, 1.0

    # Parameter sweep over Euler step count n
    sweep = []
    for n in [1, 2, 5, 10, 20, 50, 100, 200]:
        sx, sy = _euler_straight(x0, y0, x1, y1, n)
        cx, cy = _euler_curved(x0, y0, x1, y1, n)
        straight_err = math.hypot(sx - x1, sy - y1)
        curved_err = math.hypot(cx - x1, cy - y1)
        sweep.append({
            "n_steps": n,
            "straight_endpoint_err": round(straight_err, 6),
            "curved_endpoint_err": round(curved_err, 6),
            "curved_exceeds_0_05": curved_err > 0.05,
        })

    err_n1_straight = sweep[0]["straight_endpoint_err"]
    err_n2_curved = sweep[1]["curved_endpoint_err"]
    err_n200_curved = sweep[-1]["curved_endpoint_err"]
    # Crossover: first n where curved error drops <= 0.05
    crossover_n = next((row["n_steps"] for row in sweep if not row["curved_exceeds_0_05"]), None)

    passed = (
        err_n1_straight < 1e-9
        and err_n2_curved > 1.0
        and err_n200_curved < 0.05
        and crossover_n is not None
        and crossover_n >= 50
    )

    return {
        "lab_id": "lab06_straight_paths_vs_curved_trajectories",
        "topic": "Straight Paths vs Curved Trajectories",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "straight_err_at_1_step": err_n1_straight,
            "curved_err_at_2_steps": err_n2_curved,
            "curved_err_at_200_steps": err_n200_curved,
            "curved_crossover_steps_below_0_05": crossover_n,
        },
        "sweep": sweep,
        "passed": passed,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
