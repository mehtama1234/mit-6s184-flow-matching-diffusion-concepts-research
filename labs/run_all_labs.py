#!/usr/bin/env python3
"""Deterministic Zero-GPU Lab Runner."""
from __future__ import annotations

import importlib.util
import json
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    labs_dir = Path(__file__).resolve().parent
    repo_root = labs_dir.parent
    out_path = repo_root / "data" / "exports" / "lab-verification-results.json"

    results = []
    for py_file in sorted(labs_dir.glob("lab*.py")):
        spec = importlib.util.spec_from_file_location(py_file.stem, py_file)
        if spec is None or spec.loader is None:
            continue
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if hasattr(mod, "simulate"):
            res = mod.simulate()
            results.append(res)
            status = "PASS" if res.get("passed", True) else "FAIL"
            print(f"[{status}] {res.get('lab_id', py_file.stem)}: {res.get('metrics', {})}")

    payload = {
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "labs_count": len(results),
        "all_passed": all(r.get("passed", True) for r in results),
        "labs": results,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(results)} lab results -> {out_path}")
    return 0 if payload["all_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
