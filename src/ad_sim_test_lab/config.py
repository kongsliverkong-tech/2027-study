from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class Scenario:
    case_id: str
    description: str
    seed: int
    dt_s: float
    duration_s: float
    ego_speed_mps: float
    ego_position_m: float
    ego_length_m: float
    response_delay_s: float
    max_brake_mps2: float
    aeb_ttc_trigger_s: float
    lead_speed_mps: float
    lead_position_m: float
    lead_length_m: float
    lead_brake_start_s: float
    lead_brake_decel_mps2: float
    collision_forbidden: bool
    minimum_gap_m: float
    minimum_ttc_s: float
    max_abs_ego_accel_mps2: float


def _positive(value: Any, field: str, allow_zero: bool = False) -> float:
    try:
        result = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field} must be numeric") from exc
    if result < 0 or (result == 0 and not allow_zero):
        qualifier = "non-negative" if allow_zero else "positive"
        raise ValueError(f"{field} must be {qualifier}")
    return result


def load_scenario(path: str | Path) -> Scenario:
    source = Path(path)
    with source.open(encoding="utf-8") as handle:
        raw = yaml.safe_load(handle)
    if not isinstance(raw, dict):
        raise ValueError("scenario root must be a mapping")
    required = ["case_id", "simulation", "ego", "lead", "oracle"]
    missing = [key for key in required if key not in raw]
    if missing:
        raise ValueError(f"scenario missing required fields: {', '.join(missing)}")
    sim, ego, lead, oracle = raw["simulation"], raw["ego"], raw["lead"], raw["oracle"]
    if not all(isinstance(section, dict) for section in (sim, ego, lead, oracle)):
        raise ValueError("simulation, ego, lead and oracle must be mappings")
    scenario = Scenario(
        case_id=str(raw["case_id"]),
        description=str(raw.get("description", "")),
        seed=int(raw.get("seed", 0)),
        dt_s=_positive(sim.get("dt_s"), "simulation.dt_s"),
        duration_s=_positive(sim.get("duration_s"), "simulation.duration_s"),
        ego_speed_mps=_positive(ego.get("initial_speed_mps"), "ego.initial_speed_mps", allow_zero=True),
        ego_position_m=float(ego.get("initial_position_m", 0.0)),
        ego_length_m=_positive(ego.get("vehicle_length_m"), "ego.vehicle_length_m"),
        response_delay_s=_positive(ego.get("response_delay_s", 0.0), "ego.response_delay_s", allow_zero=True),
        max_brake_mps2=_positive(ego.get("max_brake_mps2"), "ego.max_brake_mps2"),
        aeb_ttc_trigger_s=_positive(ego.get("aeb_ttc_trigger_s"), "ego.aeb_ttc_trigger_s"),
        lead_speed_mps=_positive(lead.get("initial_speed_mps"), "lead.initial_speed_mps", allow_zero=True),
        lead_position_m=float(lead.get("initial_position_m")),
        lead_length_m=_positive(lead.get("vehicle_length_m"), "lead.vehicle_length_m"),
        lead_brake_start_s=_positive(lead.get("brake_start_s"), "lead.brake_start_s", allow_zero=True),
        lead_brake_decel_mps2=_positive(lead.get("brake_decel_mps2"), "lead.brake_decel_mps2"),
        collision_forbidden=bool(oracle.get("collision_forbidden", True)),
        minimum_gap_m=_positive(oracle.get("minimum_gap_m"), "oracle.minimum_gap_m", allow_zero=True),
        minimum_ttc_s=_positive(oracle.get("minimum_ttc_s"), "oracle.minimum_ttc_s", allow_zero=True),
        max_abs_ego_accel_mps2=_positive(oracle.get("max_abs_ego_accel_mps2"), "oracle.max_abs_ego_accel_mps2"),
    )
    if scenario.lead_position_m <= scenario.ego_position_m + scenario.ego_length_m:
        raise ValueError("lead initial position must be ahead of ego front")
    return scenario
