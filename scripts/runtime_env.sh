#!/usr/bin/env bash
# Source this file from a bash shell before running the local study exercises.
# This file records the exact, persistent runtime locations on this computer.

if [[ -n "${BASH_SOURCE[0]:-}" ]]; then
  _study_script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
  export STUDY_ROOT="$(cd "${_study_script_dir}/.." && pwd)"
else
  echo "Please source this file from bash: source scripts/runtime_env.sh" >&2
  return 1 2>/dev/null || exit 1
fi

export STUDY_PY="${STUDY_ROOT}/.venv/bin/python"
export METADRIVE_PY="/home/hry/CLRerNet/.runtime_envs/metadrive-py311-shared/bin/python"
export SUMO_HOME="/home/hry/CLRerNet/.runtime_envs/sumo-1.12.0"
export SUMO_LIB_HOME="/home/hry/CLRerNet/.runtime_envs/sumo-1.12.0-deps/usr/lib/x86_64-linux-gnu"
export SUMO_TOOLS="${SUMO_HOME}/usr/lib/python3.10/site-packages"
export ROS_IMAGE="docker.1ms.run/library/ros:humble-ros-base-jammy"

export PATH="${SUMO_HOME}/usr/bin:${PATH}"
export LD_LIBRARY_PATH="${SUMO_LIB_HOME}${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}"
export PYTHONPATH="${SUMO_TOOLS}${PYTHONPATH:+:${PYTHONPATH}}"

for _study_required in "${STUDY_PY}" "${METADRIVE_PY}" "${SUMO_HOME}/usr/bin/sumo"; do
  if [[ ! -x "${_study_required}" ]]; then
    echo "Missing required runtime: ${_study_required}" >&2
    return 1 2>/dev/null || exit 1
  fi
done
unset _study_required _study_script_dir
