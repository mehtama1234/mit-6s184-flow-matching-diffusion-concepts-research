#!/usr/bin/env python3
"""Zero-GPU Lab 05: Latent-Space Diffusion Compression & Bottleneck Crossover."""
from __future__ import annotations

import math
import random


def simulate(seed: int = 184) -> dict:
    rng = random.Random(seed)
    # Signal has d_sem=4 semantic dimensions (unit variance) and d_tex=12 high-freq texture dimensions (std=0.12)
    d_sem = 4
    d_tex = 12
    d_total = d_sem + d_tex
    n_samples = 200
    n_steps = 25

    # Generate deterministic orthonormal-basis-aligned data for clarity
    samples = []
    for _ in range(n_samples):
        sem = [rng.gauss(0.0, 1.0) for _ in range(d_sem)]
        tex = [rng.gauss(0.0, 0.12) for _ in range(d_tex)]
        samples.append(sem + tex)

    # Parameter sweep over latent bottleneck dimension k
    sweep = []
    for k in [1, 2, 4, 8, 16]:
        # Encoder keeps top-k dimensions; decoder reconstructs dropped dimensions as 0
        # Semantic MSE measures unrecoverable loss of semantic layout
        sem_mse = sum(
            sum(x[j] ** 2 for j in range(k, d_sem))
            for x in samples
        ) / (n_samples * d_sem)
        total_mse = sum(
            sum(x[j] ** 2 for j in range(k, d_total))
            for x in samples
        ) / (n_samples * d_total)
        # Iterative sampling compute proxy: n_steps * k^2 (attention/MLP cost per step scales with latent size)
        sampling_flops_ratio = round((k / d_total) ** 2, 4)
        # Generative difficulty proxy: total variance of retained coordinates * k
        latent_complexity = round(sum(
            sum(x[j] ** 2 for j in range(k)) for x in samples
        ) / n_samples * (k / d_total), 4)
        sweep.append({
            "latent_dim_k": k,
            "semantic_loss_mse": round(sem_mse, 4),
            "total_distortion_mse": round(total_mse, 4),
            "sampling_flops_ratio": sampling_flops_ratio,
            "latent_complexity": latent_complexity,
            "bottleneck_broken": sem_mse > 0.05,
        })

    knee = next(row for row in sweep if row["latent_dim_k"] == 4)
    over_compressed = next(row for row in sweep if row["latent_dim_k"] == 2)
    raw_pixel = next(row for row in sweep if row["latent_dim_k"] == 16)

    # Crossover check: at k=4 (Pareto knee), semantic loss is 0 and flops drop 16x;
    # below k=4 (e.g. k=2), semantic loss spikes (> 0.4) regardless of sampling steps.
    passed = (
        knee["semantic_loss_mse"] == 0.0
        and knee["sampling_flops_ratio"] < 0.1
        and over_compressed["bottleneck_broken"] is True
        and over_compressed["semantic_loss_mse"] > 0.3
        and raw_pixel["sampling_flops_ratio"] == 1.0
    )

    return {
        "lab_id": "lab05_latent_space_diffusion_compression",
        "topic": "Latent-Space Diffusion Compression",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "pareto_knee_k": 4,
            "knee_semantic_loss_mse": knee["semantic_loss_mse"],
            "knee_flops_ratio": knee["sampling_flops_ratio"],
            "crossover_k2_semantic_loss_mse": over_compressed["semantic_loss_mse"],
            "raw_pixel_k16_flops_ratio": raw_pixel["sampling_flops_ratio"],
        },
        "sweep": sweep,
        "passed": passed,
    }


if __name__ == "__main__":
    import json

    print(json.dumps(simulate(), indent=2))
