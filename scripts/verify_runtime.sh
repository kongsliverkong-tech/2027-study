#!/usr/bin/env bash
# Run the complete local prerequisite check for the 20-week main line.
set -euo pipefail
_script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source "${_script_dir}/runtime_env.sh"
cd "${STUDY_ROOT}"

echo '[1/4] project tests'
"${STUDY_PY}" -m pytest -q

echo '[2/4] SUMO and TraCI'
sumo --version | head -n 1
"${METADRIVE_PY}" -c 'import traci; print("TRACI_IMPORT_OK", traci.__file__)'

echo '[3/4] MetaDrive headless'
"${METADRIVE_PY}" scripts/metadrive_headless_smoke.py --steps 20 --seed 0 --output artifacts/metadrive_runtime_check.json

echo '[4/4] ROS 2 container'
docker image inspect "${ROS_IMAGE}" --format 'ROS_IMAGE_OK {{.Id}}'
docker run --rm -v /home/hry/CLRerNet/ros2-lab:/workspace:ro "${ROS_IMAGE}" bash -lc 'source /opt/ros/humble/setup.bash && ros2 bag --help >/dev/null && python3 /workspace/ros2_smoke.py'

echo 'RUNTIME_PREFLIGHT_PASSED'
