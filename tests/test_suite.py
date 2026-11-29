from pathlib import Path

from ad_sim_test_lab.suite import run_suite


def test_matrix_suite_produces_cases_and_report(tmp_path: Path) -> None:
    project_root = Path(__file__).resolve().parents[1]
    result = run_suite(
        project_root / "scenarios" / "aeb_toy_matrix.yaml",
        tmp_path / "artifacts",
        tmp_path / "reports",
    )
    assert result["total_cases"] == 81
    assert result["passed_cases"] + result["failed_cases"] == 81
    assert (tmp_path / "reports" / "aeb_toy_matrix_v1.csv").is_file()
