from __future__ import annotations

import argparse
import copy
import csv
import itertools
import json
from pathlib import Path
from typing import Any

import yaml

from .runner import write_artifacts


def _set_path(document: dict[str, Any], dotted_path: str, value: Any) -> None:
    section, field = dotted_path.split(".", maxsplit=1)
    if section not in document or not isinstance(document[section], dict):
        raise ValueError(f"unsupported grid path: {dotted_path}")
    document[section][field] = value


def _token(value: Any) -> str:
    return str(value).replace(".", "p").replace("-", "m")


def run_suite(suite_path: Path, artifacts_root: Path, report_dir: Path) -> dict[str, Any]:
    raw = yaml.safe_load(suite_path.read_text(encoding="utf-8"))
    if not isinstance(raw, dict) or not isinstance(raw.get("grid"), dict):
        raise ValueError("suite must contain a grid mapping")
    base_path = Path(raw["base_scenario"])
    if not base_path.is_absolute():
        base_path = suite_path.parent.parent / base_path
    base = yaml.safe_load(base_path.read_text(encoding="utf-8"))
    if not isinstance(base, dict):
        raise ValueError("base scenario must be a mapping")

    suite_id = str(raw["suite_id"])
    grid = raw["grid"]
    paths = list(grid)
    values = [grid[path] for path in paths]
    if not all(isinstance(items, list) and items for items in values):
        raise ValueError("each grid entry must be a non-empty list")

    rows: list[dict[str, Any]] = []
    suite_artifacts = artifacts_root / suite_id
    for index, combination in enumerate(itertools.product(*values), start=1):
        document = copy.deepcopy(base)
        tags = []
        for path, value in zip(paths, combination):
            _set_path(document, path, value)
            tags.append(f"{path.rsplit('.', 1)[-1]}{_token(value)}")
        case_id = f"{suite_id}_{index:03d}_" + "_".join(tags)
        document["case_id"] = case_id
        document["description"] = f"矩阵样例 {index}；" + str(raw.get("description", ""))
        case_dir = suite_artifacts / case_id
        case_dir.mkdir(parents=True, exist_ok=True)
        input_path = case_dir / "input.yaml"
        input_path.write_text(yaml.safe_dump(document, allow_unicode=True, sort_keys=False), encoding="utf-8")
        payload = write_artifacts(input_path, case_dir / "run")
        metrics, verdict = payload["metrics"], payload["verdict"]
        row = {
            "case_id": case_id,
            "passed": verdict["passed"],
            "reasons": "|".join(verdict["reasons"]),
            "minimum_gap_m": metrics["minimum_gap_m"],
            "minimum_ttc_s": metrics["minimum_ttc_s"],
            "collision": metrics["collision"],
            "first_aeb_time_s": metrics["first_aeb_time_s"],
        }
        rows.append(row)

    report_dir.mkdir(parents=True, exist_ok=True)
    csv_path = report_dir / f"{suite_id}.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    passed = sum(bool(row["passed"]) for row in rows)
    summary = {
        "suite_id": suite_id,
        "total_cases": len(rows),
        "passed_cases": passed,
        "failed_cases": len(rows) - passed,
        "pass_rate": passed / len(rows),
        "csv": str(csv_path),
    }
    (report_dir / f"{suite_id}.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    markdown = [
        f"# {suite_id}",
        "",
        f"- 总样例：{summary['total_cases']}",
        f"- 通过：{summary['passed_cases']}",
        f"- 失败：{summary['failed_cases']}",
        f"- 通过率：{summary['pass_rate']:.2%}",
        "",
        "失败样例不是删除对象，而是后续分析与复现的输入。完整逐例指标见同名 CSV。",
        "",
    ]
    (report_dir / f"{suite_id}.md").write_text("\n".join(markdown), encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Execute a YAML parameter matrix.")
    parser.add_argument("--suite", required=True, type=Path)
    parser.add_argument("--artifacts-root", default=Path("artifacts/suites"), type=Path)
    parser.add_argument("--report-dir", default=Path("reports/generated"), type=Path)
    args = parser.parse_args()
    print(json.dumps(run_suite(args.suite, args.artifacts_root, args.report_dir), ensure_ascii=False))


if __name__ == "__main__":
    main()
