# Robot Modeling, Simulation, and Control with ROS 2

Part 2 of the Mastering ROS 2 for Robotics Programming learning pathway on Coursera. [Course page](https://www.coursera.org/learn/packt-robot-modeling-simulation-and-control-with-ros-2-4cl0j) and [specialization](https://www.coursera.org/specializations/packt-mastering-ros-2-for-robotics-programming) were checked on 2027-01-01. This is a continuation of the lab; [Part 1](../01-mastering-ros2-part1/README.md) is preserved.

**Current progress: Module 1 in progress.** The standalone two-DOF RRBot is copied unchanged and validates. A new headless test verifies description/joint-state/TF data at two configurations. Historical GUI startup is user-reported; final RViz rendering and slider movement remain pending.

| Navigation | Purpose |
| --- | --- |
| [Syllabus](syllabus.md) | Current study scope and planned extensions |
| [Progress](progress.md) | Studied, historical, new verified and pending evidence |
| [Module 1](modules/01-robot-3d-modeling/README.md) | Lessons and actual practicals |
| [Canonical URDF](modules/01-robot-3d-modeling/practicals/01-simple-rrbot/simple_rrbot.urdf) | One source of truth |
| [Evidence](modules/01-robot-3d-modeling/evidence/README.md) | Tests actually run and what they establish |
| [Revision](modules/01-robot-3d-modeling/revision/README.md) | Original notes and preserved PDF |

Use the native source-built Jazzy base and tools venv for this module. It does not depend on Part 1's workspace overlay and does not yet contain a ROS description package. No colcon build is required just to validate the standalone file.

```bash
source ~/ros2-tools/bin/activate
source ~/ros2_jazzy/install/setup.bash
check_urdf courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/practicals/01-simple-rrbot/simple_rrbot.urdf
ROS_LOG_DIR=/tmp/rrbot-test-logs python scripts/smoke-test-rrbot.py
```

Commands start at repository root. The bounded test uses domain 96 by default, starts only its own headless publishers and cleans them up. It is new follow-on verification, not a replay of a completed GUI practical. No hardware is controlled.
