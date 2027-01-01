# Practical 04 — Topics and TF

**Verified in repo** for the new bounded headless harness on 2027-01-01. Manual topic echo, tf2_echo and RViz TF-display checks remain **Planned**.

Commands assume a fresh Bash terminal at the repository root. For this module source only the tools venv and native base (example local paths):

```bash
source ~/ros2-tools/bin/activate
source ~/ros2_jazzy/install/setup.bash
export MODEL="$PWD/courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/practicals/01-simple-rrbot/simple_rrbot.urdf"
```

Do not source the Part 1 overlay for this standalone model. No colcon package is needed to parse URDF. All participating terminals need matching domain configuration; automated checks use isolated domain 96 and temporary logs. GUI commands require a desktop/display and are manual practice unless explicitly recorded as verified.

## New automated check

```bash
ROS_LOG_DIR=/tmp/rrbot-test-logs python scripts/smoke-test-rrbot.py
```

The [harness](../../../../../../scripts/smoke-test-rrbot.py) starts robot_state_publisher using the canonical file and the non-GUI joint_state_publisher with specified zero positions. It checks retained description, joint names/positions and TF2 composition, then stops its own processes. It uses domain 96 by default; avoid other publishers on that domain. All waits are bounded. It neither opens RViz nor applies physical control.

Observed world -> single_rrbot_link3 origin: (0,0,1.2) m at q=(0,0), and approximately (0.479426,0,1.077583) m at q=(0.5,-0.25). Orientation is rotation about Y by q1+q2. See [actual output](../../evidence/headless-smoke-test.txt). This frame is the final hinge, not the visible distal tip.

## Manual follow-on commands — not executed as a transcript

With the three-terminal workflow running and an extra shell sourced identically:

```bash
ros2 node list
ros2 topic list
ros2 topic info /robot_description -v
ros2 topic echo /robot_description --qos-durability transient_local --once
ros2 topic info /joint_states
ros2 topic echo /joint_states --once
ros2 run tf2_ros tf2_echo world single_rrbot_link3
```

Expect String data containing URDF, JointState names/positions with a timestamp, and transforms that follow the configured angles. Exact CLI formatting is version-dependent. These expected outputs are not invented captures. Stop continuous echo tools with Ctrl+C.

| Topic | Type | Publisher / role |
| --- | --- | --- |
| /robot_description | std_msgs/msg/String | Robot State Publisher; retained URDF in this setup |
| /joint_states | sensor_msgs/msg/JointState | Joint publisher/GUI; names and positions into Robot State Publisher |
| /tf | tf2_msgs/msg/TFMessage | Robot State Publisher; moving-joint transforms |
| /tf_static | tf2_msgs/msg/TFMessage | Robot State Publisher; fixed-joint transforms |

```mermaid
flowchart LR
  U[URDF file] --> R[Robot State Publisher]
  R -->|/robot_description| J[Joint State Publisher GUI]
  J -->|/joint_states| R
  R -->|/robot_description| V[RViz2]
  R -->|/tf and /tf_static| V
```
