#!/usr/bin/env bash
set -e
lab_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
lab_venv="${ROS_TOOLS_VENV:-$HOME/ros2-tools}"
lab_base="${ROS_BASE_SETUP:-$HOME/ros2_jazzy/install/setup.bash}"
[[ -f "$lab_venv/bin/activate" && -f "$lab_base" ]] || {
  echo 'Set ROS_TOOLS_VENV and ROS_BASE_SETUP to an installed ROS environment.' >&2
  exit 1
}
source "$lab_venv/bin/activate"
source "$lab_base"
cd "$lab_root/courses/01-mastering-ros2-part1/ros2_ws"
export ROS_LOG_DIR="$PWD/log/ros"
# Build against the base, without sourcing the original coursework overlay.
colcon build --symlink-install --packages-up-to master_ros2_pkg "$@"
