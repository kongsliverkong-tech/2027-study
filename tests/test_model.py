from ad_sim_test_lab.config import Scenario
from ad_sim_test_lab.model import calculate_ttc, run_following_scenario


def make_scenario(**overrides):
    values = dict(case_id='test', description='test', seed=1, dt_s=0.1, duration_s=2.0,
                  ego_speed_mps=10.0, ego_position_m=0.0, ego_length_m=4.0, response_delay_s=0.0,
                  max_brake_mps2=8.0, aeb_ttc_trigger_s=2.0, lead_speed_mps=5.0,
                  lead_position_m=30.0, lead_length_m=4.0, lead_brake_start_s=10.0,
                  lead_brake_decel_mps2=4.0, collision_forbidden=True, minimum_gap_m=1.0,
                  minimum_ttc_s=0.2, max_abs_ego_accel_mps2=8.1)
    values.update(overrides)
    return Scenario(**values)


def test_ttc_is_none_when_not_closing():
    assert calculate_ttc(10.0, 5.0, 5.0) is None


def test_ttc_is_zero_for_overlap():
    assert calculate_ttc(0.0, 5.0, 0.0) == 0.0


def test_aeb_activates_after_trigger_and_delay():
    states = run_following_scenario(make_scenario(lead_position_m=15.0))
    assert any(state.aeb_triggered for state in states)


def test_identical_inputs_produce_identical_trajectory():
    scenario = make_scenario(lead_position_m=18.0)
    assert run_following_scenario(scenario) == run_following_scenario(scenario)
