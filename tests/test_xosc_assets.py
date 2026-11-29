from pathlib import Path

from ad_sim_test_lab.xosc_check import validate_xosc


def test_aeb_xosc_has_required_test_entities_and_conditions() -> None:
    root = Path(__file__).resolve().parents[1]
    result = validate_xosc(root / "openscenario" / "AEB_FollowLead.xosc")
    assert result["valid_structure"]
    assert result["entities"] == ["Ego", "Lead"]
