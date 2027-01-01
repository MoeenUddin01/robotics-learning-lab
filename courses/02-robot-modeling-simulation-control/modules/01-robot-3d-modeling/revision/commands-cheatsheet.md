# Module 1 commands cheat sheet

Run from repository root in Bash unless a cd is shown. Source the tools venv and native base in each shell. Historical mutation commands are preserved in their own document; do not replay them as setup prerequisites.

## Setup — inspected current environment

```bash
source ~/ros2-tools/bin/activate
source ~/ros2_jazzy/install/setup.bash
export MODEL="$PWD/courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/practicals/01-simple-rrbot/simple_rrbot.urdf"
python --version
/usr/bin/python3 --version
command -v colcon
command -v rosdep
command -v check_urdf
ros2 pkg list | grep -E 'rviz2|robot_state_publisher|joint_state_publisher|python_qt_binding|urdf|xacro'
```

The module has no colcon package to build. xacro/urdf_tutorial were not found. The Part 1 overlay is unnecessary.

## Validation — newly run on the actual copy

```bash
check_urdf "$MODEL"
cmp ~/robotics_ws/simple_rrbot.urdf "$MODEL"
```

Both files were validated; final file-identity checks use SHA-256 as well. See [saved output](../evidence/check-urdf.txt).

## Three-terminal visualization — historical startup, final visual test pending

```bash
# Terminal 1
ros2 run robot_state_publisher robot_state_publisher "$MODEL"
# Terminal 2, venv/base sourced there too
ros2 run joint_state_publisher_gui joint_state_publisher_gui
# Terminal 3, venv/base sourced there too
rviz2
```

The historical file-argument form is supported by the installed node but deprecated. A future launch implementation should pass the actual URDF string as robot_description. In RViz: Fixed Frame world; Add RobotModel; source Topic /robot_description; Reliable + Transient Local; visuals enabled and Alpha 1. Move both sliders and record actual results. Stop owned processes with Ctrl+C. No final visual success is claimed.

## New headless follow-on verification — actually run

```bash
ROS_LOG_DIR=/tmp/rrbot-test-logs python scripts/smoke-test-rrbot.py
```

Uses isolated domain 96 by default and cleans up its own publishers. Checks retained description, joint states and TF at two configurations. [Actual output](../evidence/headless-smoke-test.txt). This is not a GUI check or the CLI transcript below.

## Follow-on manual diagnostics — planned commands

```bash
ros2 node list
ros2 topic list
ros2 topic info /robot_description -v
ros2 topic echo /robot_description --qos-durability transient_local --once
ros2 topic info /joint_states
ros2 topic echo /joint_states --once
ros2 run tf2_ros tf2_echo world single_rrbot_link3
```

Use another sourced shell while the publishers run. These CLI commands were not captured during this integration. New graph generation and its warnings are recorded in [diagram instructions](../practicals/01-simple-rrbot/diagrams/README.md).

## Troubleshooting — read before changing anything

```bash
python -c "from PyQt5 import QtCore; print(QtCore.QT_VERSION_STR)"
ls -l "$MODEL"
```

Historical apt, git checkout, venv edit, rosdep Noble override and colcon commands are preserved with context in [native setup history](../troubleshooting/native-jazzy-source-build.md). No large rebuild or system modification was needed now. Do not blindly apply old-platform dependency workarounds.
