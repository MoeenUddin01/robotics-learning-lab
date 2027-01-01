# Robot State Publisher and TF data flow

## Status

**Verified in repo for headless data flow; GUI TF display Planned**. Part 2 Module 1 remains in progress. See [evidence register](../../evidence/README.md).

## Learning objectives

- Trace description and transform streams separately.
- Read JointState fields.
- Verify a composed transform at known angles.

## Explanation and real-robot analogy

Robot State Publisher reads the URDF, publishes robot_description, and computes link transforms using joint positions. Joint State Publisher (or its GUI) receives the description and supplies joint positions on the plural /joint_states topic. RViz needs both the model and TF; it is misleading to draw these as a single linear message chain.

The description publisher in the inspected standard setup offers a reliable, transient-local String topic. Fixed joints are broadcast on /tf_static, while moving joint transforms are published on /tf. A late subscriber needs suitable durability to retrieve retained description/static transform data.

sensor_msgs/msg/JointState contains a header timestamp plus name, position, velocity and effort arrays. Names identify which joints the values belong to. Some arrays may be empty when those measurements are not supplied. A GUI position is an input for visualization, not measured hardware feedback or a motor torque command.

Think of a stage map sent once plus live hinge angle updates sent repeatedly. Forward kinematics combines both. The new follow-on headless test starts the actual installed state publishers on a separate domain and checks data without opening a window. It verified a retained description matching the copied file, the two expected joint positions and composed world-to-link3 transforms at zero and nonzero angles.

At q1=0.5 and q2=-0.25 radians, link3's origin depends on q1 because joint2 lies one metre along link2. q2 changes link3's orientation and its visual tip, not the location of its own hinge frame. The new test checks translation against (sin(q1),0,0.2+cos(q1)) and rotation about Y by q1+q2.

```mermaid
flowchart LR
  U[URDF file] --> R[Robot State Publisher]
  R -->|/robot_description| J[Joint State Publisher GUI]
  J -->|/joint_states| R
  R -->|/robot_description| V[RViz2]
  R -->|/tf and /tf_static| V
```


## Key terminology

TF: timestamped coordinate-frame transforms. /tf_static: fixed transforms. /tf: changing transforms. Forward kinematics: joint values to frame poses. Header: time/frame metadata.

## Actual source and evidence

- [Canonical standalone RRBot URDF](../../practicals/01-simple-rrbot/simple_rrbot.urdf)
- [Historical versus new verification](../../evidence/README.md)

This lesson's title is a personal study heading, not an invented official course sublesson. Planned features have no implementation link because no such source exists.

## Commands and prerequisites

Commands assume a fresh Bash terminal at the repository root. For this module source only the tools venv and native base (example local paths):

```bash
source ~/ros2-tools/bin/activate
source ~/ros2_jazzy/install/setup.bash
export MODEL="$PWD/courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/practicals/01-simple-rrbot/simple_rrbot.urdf"
```

Do not source the Part 1 overlay for this standalone model. No colcon package is needed to parse URDF. All participating terminals need matching domain configuration; automated checks use isolated domain 96 and temporary logs. GUI commands require a desktop/display and are manual practice unless explicitly recorded as verified.

```bash
# New automated verification, with automatic process cleanup:
ROS_LOG_DIR=/tmp/rrbot-test-logs python scripts/smoke-test-rrbot.py
# Manual follow-on diagnostics while the three-terminal workflow runs:
ros2 topic info /robot_description -v
ros2 topic echo /robot_description --qos-durability transient_local --once
ros2 topic echo /joint_states --once
ros2 run tf2_ros tf2_echo world single_rrbot_link3
```

## Observed or expected results

Observed in the new automated test: link3 xyz=(0,0,1.2) at zero and approximately (0.479426,0,1.077583) at (0.5,-0.25). The separate CLI topic echo, tf2_echo and RViz TF-display exercises were not run; do not treat the automated check as a transcript of those commands.

## Common errors and fixes

No dynamic transform: confirm joint names match and /joint_states arrives. Late subscriber misses description: request transient-local durability. Wrong composed pose: distinguish the last joint frame from the distal visual tip.

## Exercise

Run tf2_echo manually while moving one slider, recording the exact joint value and which translation/orientation components change. This remains a planned manual diagnostic.

## Self-check questions with answers

1. **Which node computes link transforms?**

   Robot State Publisher.

2. **Which topic carries joint angles?**

   /joint_states, plural.

3. **Why two streams into RViz?**

   Geometry comes from the description; poses come from TF.

4. **Does the automated test prove slider movement?**

   No; it uses the non-GUI joint publisher at fixed test configurations.

## References

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.
