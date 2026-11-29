#!/usr/bin/env python3
"""Run a small, reproducible headless MetaDrive test and save test evidence."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from metadrive import MetaDriveEnv


def main() -> int:
    parser = argparse.ArgumentParser(description="MetaDrive headless reset-and-step smoke test")
    parser.add_argument("--steps", type=int, default=50, help="maximum simulation steps")
    parser.add_argument("--seed", type=int, default=0, help="scenario seed")
    parser.add_argument("--output", type=Path, required=True, help="JSON result path")
    args = parser.parse_args()
    if args.steps < 1:
        raise ValueError("--steps must be at least 1")

    env = MetaDriveEnv({
        "use_render": False,
        "num_scenarios": 1,
        "start_seed": args.seed,
        "log_level": 50,
    })
    try:
        _, _ = env.reset(seed=args.seed)
        rewards: list[float] = []
        costs: list[float] = []
        final_info: dict = {}
        terminated = truncated = False
        for _ in range(args.steps):
            _, reward, terminated, truncated, final_info = env.step([0.0, 0.2])
            rewards.append(float(reward))
            costs.append(float(final_info["cost"]))
            if terminated or truncated:
                break
    finally:
        env.close()

    result = {
        "simulator": "MetaDrive",
        "mode": "headless",
        "seed": args.seed,
        "requested_steps": args.steps,
        "executed_steps": len(rewards),
        "total_reward": sum(rewards),
        "max_cost": max(costs),
        "crash": bool(final_info["crash"]),
        "terminated": bool(terminated),
        "truncated": bool(truncated),
        "passed": bool(rewards) and not bool(final_info["crash"]),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
