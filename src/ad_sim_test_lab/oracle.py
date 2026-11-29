from __future__ import annotations

from dataclasses import dataclass, asdict

from .config import Scenario
from .metrics import Metrics


@dataclass(frozen=True)
class Verdict:
    passed: bool
    reasons: list[str]

    def to_dict(self) -> dict[str, bool | list[str]]:
        return asdict(self)


def evaluate(scenario: Scenario, metrics: Metrics) -> Verdict:
    reasons: list[str] = []
    if scenario.collision_forbidden and metrics.collision:
        reasons.append("collision_detected")
    if metrics.minimum_gap_m < scenario.minimum_gap_m:
        reasons.append(f"minimum_gap_below_threshold:{metrics.minimum_gap_m:.3f}<{scenario.minimum_gap_m:.3f}")
    if metrics.minimum_ttc_s is not None and metrics.minimum_ttc_s < scenario.minimum_ttc_s:
        reasons.append(f"minimum_ttc_below_threshold:{metrics.minimum_ttc_s:.3f}<{scenario.minimum_ttc_s:.3f}")
    if metrics.max_abs_ego_accel_mps2 > scenario.max_abs_ego_accel_mps2:
        reasons.append(f"ego_accel_above_limit:{metrics.max_abs_ego_accel_mps2:.3f}>{scenario.max_abs_ego_accel_mps2:.3f}")
    return Verdict(passed=not reasons, reasons=reasons)
