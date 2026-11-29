from __future__ import annotations

import argparse
import csv
import json
import shutil
from pathlib import Path

from .config import load_scenario
from .metrics import calculate_metrics
from .model import run_following_scenario
from .oracle import evaluate


def write_artifacts(scenario_path: Path, output_dir: Path) -> dict:
    scenario = load_scenario(scenario_path)
    states = run_following_scenario(scenario)
    metrics = calculate_metrics(states)
    verdict = evaluate(scenario, metrics)
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(scenario_path, output_dir / 'scenario.yaml')
    with (output_dir / 'trajectory.csv').open('w', newline='', encoding='utf-8') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(states[0].to_dict()))
        writer.writeheader()
        writer.writerows(state.to_dict() for state in states)
    payload = {
        'case_id': scenario.case_id,
        'description': scenario.description,
        'scenario': scenario.__dict__,
        'metrics': metrics.to_dict(),
        'verdict': verdict.to_dict(),
    }
    (output_dir / 'metrics.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
    summary = [f'# {scenario.case_id}', '', f'判定：{"PASS" if verdict.passed else "FAIL"}', '',
               '## 指标', '', f'- 碰撞：{metrics.collision}', f'- 最小间距：{metrics.minimum_gap_m:.3f} m',
               f'- 最小 TTC：{metrics.minimum_ttc_s if metrics.minimum_ttc_s is not None else "无闭合"} s',
               f'- 首次 AEB：{metrics.first_aeb_time_s} s', f'- 最大制动绝对值：{metrics.max_abs_ego_accel_mps2:.3f} m/s2',
               '', '## 原因', '']
    summary.extend(f'- {reason}' for reason in verdict.reasons or ['无，满足当前配置中的所有判定条件。'])
    (output_dir / 'summary.md').write_text('\n'.join(summary) + '\n', encoding='utf-8')
    reproduce = f'python -m ad_sim_test_lab.runner --scenario {scenario_path} --output {output_dir}\n'
    reproduce_path = output_dir / 'reproduce.sh'
    reproduce_path.write_text('#!/usr/bin/env bash\nset -euo pipefail\n' + reproduce, encoding='utf-8')
    reproduce_path.chmod(0o755)
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description='Run a reproducible toy following scenario.')
    parser.add_argument('--scenario', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    payload = write_artifacts(args.scenario, args.output)
    print(json.dumps({'case_id': payload['case_id'], **payload['verdict']}, ensure_ascii=False))


if __name__ == '__main__':
    main()
