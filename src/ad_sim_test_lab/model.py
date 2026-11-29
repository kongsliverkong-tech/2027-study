from __future__ import annotations

from dataclasses import dataclass, asdict

from .config import Scenario


@dataclass(frozen=True)
class State:
    time_s: float
    ego_position_m: float
    ego_speed_mps: float
    ego_accel_mps2: float
    lead_position_m: float
    lead_speed_mps: float
    lead_accel_mps2: float
    gap_m: float
    ttc_s: float | None
    aeb_triggered: bool

    def to_dict(self) -> dict[str, float | bool | None]:
        return asdict(self)


def calculate_ttc(gap_m: float, ego_speed_mps: float, lead_speed_mps: float) -> float | None:
    closing_speed = ego_speed_mps - lead_speed_mps
    if gap_m <= 0:
        return 0.0
    if closing_speed <= 0:
        return None
    return gap_m / closing_speed


def run_following_scenario(scenario: Scenario) -> list[State]:
    dt = scenario.dt_s
    ego_position, ego_speed = scenario.ego_position_m, scenario.ego_speed_mps
    lead_position, lead_speed = scenario.lead_position_m, scenario.lead_speed_mps
    aeb_requested_at: float | None = None
    states: list[State] = []
    steps = int(round(scenario.duration_s / dt)) + 1

    for step in range(steps):
        time_s = round(step * dt, 10)
        gap = lead_position - ego_position - (scenario.ego_length_m + scenario.lead_length_m) / 2.0
        ttc = calculate_ttc(gap, ego_speed, lead_speed)
        should_request_aeb = ttc is not None and ttc <= scenario.aeb_ttc_trigger_s
        if should_request_aeb and aeb_requested_at is None:
            aeb_requested_at = time_s
        aeb_active = aeb_requested_at is not None and time_s - aeb_requested_at >= scenario.response_delay_s
        ego_accel = -scenario.max_brake_mps2 if aeb_active and ego_speed > 0 else 0.0
        lead_accel = -scenario.lead_brake_decel_mps2 if time_s >= scenario.lead_brake_start_s and lead_speed > 0 else 0.0
        states.append(State(time_s, ego_position, ego_speed, ego_accel, lead_position, lead_speed,
                            lead_accel, gap, ttc, aeb_active))
        ego_position += ego_speed * dt + 0.5 * ego_accel * dt * dt
        lead_position += lead_speed * dt + 0.5 * lead_accel * dt * dt
        ego_speed = max(0.0, ego_speed + ego_accel * dt)
        lead_speed = max(0.0, lead_speed + lead_accel * dt)
    return states
