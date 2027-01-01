# Robotics Learning Lab

My hands-on robotics engineering learning journey — ROS 2, C++, Python, DDS, robot communication, practical projects, experiments, and documented lessons.

## Why I am learning robotics

This lab connects software concepts to practical robot behavior: how separate programs exchange data, how to diagnose failures, and how to build increasingly capable systems. It preserves working code, explanations, experiments, and the next questions to investigate. It is a learning record, not a certificate or a claim of production robot deployment.

## Current progress

As of **2027-01-01**, two original ROS packages containing nine source/configuration files have been copied without modification. Four C++ executables build and run: standard and custom publisher/subscriber pairs. A new verification harness confirms both pairs and RELIABLE/BEST_EFFORT QoS compatibility. The CMake build emits non-fatal compatibility warnings; `colcon test` discovers zero package tests. See the [verification report](courses/01-mastering-ros2-part1/VERIFICATION.md).

Lessons 2-5 have verified practical evidence. Lesson 1 is implemented but unverified as a complete practical (turtlesim has not been exercised). Parameters, launch/YAML, services, actions, executors/callback-group comparisons, and lifecycle nodes remain planned in the learner's source. Knowing a concept or having a demo installed does not establish coursework completion.

Part 2, **Robot Modeling, Simulation, and Control with ROS 2**, is now [in progress](courses/02-robot-modeling-simulation-control/README.md). Module 1 preserves the actual two-DOF RRBot URDF and the original 11-page revision PDF. Both original/copy models validate; a new headless check verifies retained description, joint states and composed TF at two configurations. Final RViz rendering and responsive slider movement remain pending. Historical package builds and GUI startup are labeled separately from new evidence.

## Navigation

| Area | Purpose |
| --- | --- |
| [Learning roadmap](LEARNING_ROADMAP.md) | Current ROS 2 work and future subjects |
| [Progress](PROGRESS.md) | Status, evidence, next steps and verification dates |
| [First course](courses/01-mastering-ros2-part1/README.md) | Provisional course identity, practicals and source inventory |
| [Part 2: modeling, simulation and control](courses/02-robot-modeling-simulation-control/README.md) | Module 1 lessons, canonical RRBot and evidence |
| [Part 2 revision and original PDF](courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/revision/README.md) | Editable modeling notes and preserved 11-page guide |
| [Reusable packages](courses/01-mastering-ros2-part1/ros2_ws/src) | C++ code and custom message definition |
| [Revision notes](courses/01-mastering-ros2-part1/revision/README.md) | Editable masters and generated PDFs |
| [Projects](projects/README.md) | Practical project record |
| [Notes](notes/README.md) | C++, Python, Linux and robotics foundations |
| [References](resources/references.md) / [Glossary](resources/glossary.md) | Primary sources and terminology |
| [Scripts](scripts/README.md) | Setup, build, smoke test, sync and document generation |
| [License decision](LICENSE-DECISION.md) | Owner decision required before applying a license |

## Development environment and technologies

The inspected local host runs Ubuntu 26.04.1, source-built ROS 2 Jazzy, Python 3.14.4 in a tools venv, C++17, ament/CMake, colcon and Fast DDS through `rmw_fastrtps_cpp`. Local source installation is a custom environment, not an assertion of official Jazzy binary support on Ubuntu 26.04. Python is used for tools and validation; no original Python ROS nodes were found.

The independent [CI workflow](.github/workflows/ros2-ci.yml) targets Ubuntu 24.04 and packaged Jazzy. Its new Part 2 validator step has **not run remotely**; local checks do not establish a remote CI result. Official Jazzy Ubuntu binary instructions target Noble 24.04; see [references](resources/references.md). Docker is optional, not required for this lab.

## Quick start and build

Use a fresh Bash terminal. These are example local paths, adjustable through environment variables; no `/opt/ros/jazzy` assumption is made for native development.

```bash
cd robotics-learning-lab
export ROS_TOOLS_VENV="$HOME/ros2-tools"
export ROS_BASE_SETUP="$HOME/ros2_jazzy/install/setup.bash"
bash scripts/build.sh
source scripts/setup-environment.sh
ros2 pkg executables master_ros2_pkg
python scripts/smoke-test.py
```

The build script activates the tools venv, sources the base, then executes `colcon build --symlink-install --packages-up-to master_ros2_pkg` inside the repository workspace. Setup sources the venv, base and repository overlay in that order. Do not source the original workspace overlay when validating the migrated copy. Use `local_setup.bash` for the repository overlay to keep the explicitly chosen base underlay.

To inspect the original environment separately, its order is:

```bash
source ~/ros2-tools/bin/activate
source ~/ros2_jazzy/install/setup.bash
source ~/robotics_ws/master_ros2/install/setup.bash
```

Run the original standard example in two terminals, sourcing the **repository** environment in both:

```bash
# Terminal 1
source scripts/setup-environment.sh
ros2 run master_ros2_pkg publisher_node
# Terminal 2
source scripts/setup-environment.sh
ros2 run master_ros2_pkg subscriber_node
```

Expected subscriber content: `Received: Hello from my C++ ROS 2 publisher!`. This exact message was observed in the smoke test; timestamps and logger prefixes vary. Stop both with Ctrl+C.

## Communication maps

```mermaid
flowchart LR
  P[Publisher node] -->|std_msgs/msg/String| T[std_string_topic]
  T --> S[Subscriber node]
```

```mermaid
sequenceDiagram
  participant C as Service client
  participant S as Service server
  C->>S: Request: a and b
  S-->>C: Response: sum
```

```mermaid
sequenceDiagram
  participant C as Action client
  participant S as Action server
  C->>S: Send goal
  S-->>C: Accept or reject
  S-->>C: Feedback while running
  C->>S: Optional cancellation request
  S-->>C: Final result and status
```

```mermaid
flowchart TD
  A[ROS 2 application: rclcpp or rclpy] --> B[rcl and RMW abstraction]
  B --> D[DDS RMW backend]
  D --> F[Fast DDS or Cyclone DDS]
  B --> Z[Zenoh RMW backend]
  Z --> N[Zenoh transport]
```

The service and action diagrams explain planned concepts; no corresponding learner-written servers were found. Zenoh is an alternative middleware path, not another DDS vendor.

## Project highlights and next steps

- [Standard C++ messaging](courses/01-mastering-ros2-part1/lessons/03-cpp-pub-sub/README.md): timer-driven publishing and callback-driven receipt.
- [Custom interface](courses/01-mastering-ros2-part1/lessons/04-custom-messages/README.md): `string data` and `int32 number`, with working generated types.
- [QoS experiment](courses/01-mastering-ros2-part1/lessons/05-qos/README.md): tested compatibility with a positive control.

Part 1 follow-on work includes a new `robot_speed` parameter exercise, then launch/YAML. Part 2 [Module 1](courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/README.md) now covers URDF modeling with verified parsing and headless TF; finish its visual acceptance checklist before adding Xacro, a description package and launch automation. Gazebo, MoveIt 2, Nav2, mathematics and perception remain planned in [the roadmap](LEARNING_ROADMAP.md).

## Keeping this record current

Preview source changes with `python3 scripts/sync-source.py`; use `--apply` only after reviewing the proposed files. It never deletes either tree. Review the diff, rebuild, test, update lesson status and regenerate PDFs before committing. The [source manifest](courses/01-mastering-ros2-part1/source-manifest.json) records the initial migration hashes and must not be rewritten to disguise later changes.

The Part 1 migration was published after owner approval. The new Part 2 integration is prepared locally and stops before push; no license, remote, visibility or history changes are made. Review the Part 2 evidence and current Git diff before approving its publication.
