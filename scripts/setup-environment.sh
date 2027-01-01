#!/usr/bin/env bash
# Source this script in each terminal: source scripts/setup-environment.sh
if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  echo 'Source this script: source scripts/setup-environment.sh' >&2
  exit 1
fi

_lab_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
_lab_venv="${ROS_TOOLS_VENV:-$HOME/ros2-tools}"
_lab_base="${ROS_BASE_SETUP:-$HOME/ros2_jazzy/install/setup.bash}"
_lab_overlay="$_lab_root/courses/01-mastering-ros2-part1/ros2_ws/install/local_setup.bash"

if [[ ! -f "$_lab_venv/bin/activate" || ! -f "$_lab_base" ]]; then
  echo 'Missing ROS tools venv or ROS base setup. Set ROS_TOOLS_VENV and ROS_BASE_SETUP.' >&2
  unset _lab_root _lab_venv _lab_base _lab_overlay
  return 1
fi
source "$_lab_venv/bin/activate" || return 1
source "$_lab_base" || return 1
export ROS_LOG_DIR="$_lab_root/courses/01-mastering-ros2-part1/ros2_ws/log/ros"
if [[ -f "$_lab_overlay" ]]; then
  source "$_lab_overlay" || return 1
else
  echo 'Repository overlay not built yet; run bash scripts/build.sh.'
fi
unset _lab_root _lab_venv _lab_base _lab_overlay
