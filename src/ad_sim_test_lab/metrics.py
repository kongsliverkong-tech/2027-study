from __future__ import annotations

from dataclasses import dataclass, asdict

from .model import State


@dataclass(frozen=True)
class Metrics:
    collision: bool
    minimum_gap_m: float
    minimum_ttc_s: float | None
    first_aeb_time_s: float | None
    max_abs_ego_accel_mps2: float

    def to_dict(self) -> dict[str, bool | float | None]:
        return asdict(self)


def calculate_metrics(states: list[State]) -> Metrics:
    if not states:
        raise ValueError("cannot calculate metrics for an empty trajectory")
    gaps = [state.gap_m for state in states]
    ttcs = [state.ttc_s for state in states if state.ttc_s is not None]
    active = [state.time_s for state in states if state.aeb_triggered]
    return Metrics(
        collision=any(gap <= 0 for gap in gaps),
        minimum_gap_m=min(gaps),
        minimum_ttc_s=min(ttcs) if ttcs else None,
        first_aeb_time_s=active[0] if active else None,
        max_abs_ego_accel_mps2=max(abs(state.ego_accel_mps2) for state in states),
    )
