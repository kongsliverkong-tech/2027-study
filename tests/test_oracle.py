from ad_sim_test_lab.config import Scenario
from ad_sim_test_lab.metrics import Metrics
from ad_sim_test_lab.oracle import evaluate


def scenario():
    return Scenario('test', 'test', 1, 0.1, 2.0, 10.0, 0.0, 4.0, 0.0, 8.0, 2.0,
                    5.0, 30.0, 4.0, 1.0, 4.0, True, 1.0, 0.3, 8.1)


def test_safe_metrics_pass():
    verdict = evaluate(scenario(), Metrics(False, 2.0, 0.5, 1.0, 8.0))
    assert verdict.passed
    assert verdict.reasons == []


def test_collision_and_gap_failure_are_explained():
    verdict = evaluate(scenario(), Metrics(True, -0.2, 0.1, None, 8.0))
    assert not verdict.passed
    assert 'collision_detected' in verdict.reasons
    assert any(reason.startswith('minimum_gap_below_threshold') for reason in verdict.reasons)
