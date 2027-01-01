# ROS 2 fundamentals

## Completion status

**Implemented but unverified**. The workspace and C++ nodes exist and build. The complete fundamentals/GUI exercise is unverified.

Scope and actual tests: [verification report](../../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Identify a package, workspace and overlay.
- Explain a distributed ROS graph.
- Inspect a running node and practice turtlesim separately.

## Explanation and robot analogy

ROS 2 is a set of libraries and tools for cooperating robot programs. A workspace groups packages; building creates an install space that can overlay a base installation. Unlike ROS 1, ROS 2 does not require a central ROS master for the usual DDS discovery path. A real robot resembles a team: sensing, planning and motor control each have a focused job.

## Terminology

Node: one participant in the graph. Package: unit of source/build metadata. Underlay: previously installed dependencies. Overlay: a workspace sourced above them.

## Code and evidence links

- [package metadata](../../ros2_ws/src/master_ros2_pkg/package.xml)
- [build definition](../../ros2_ws/src/master_ros2_pkg/CMakeLists.txt)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
ros2 pkg executables master_ros2_pkg
# Start publisher_node in another sourced terminal first.
ros2 node list
ros2 node info /publisher_node
# Optional GUI exercise; needs a desktop/display and turtlesim installed.
ros2 run turtlesim turtlesim_node
# In a second sourced terminal:
ros2 run turtlesim turtle_teleop_key
```

## Expected or observed results

Example, not captured: node list contains /publisher_node while it is running. The turtlesim window should show a turtle controlled by arrow keys when the teleop terminal has focus. Turtlesim is installed locally, but the GUI exercise was not run.

## Common errors and fixes

Package not found: source the base and repository overlay. GUI cannot open: use a desktop terminal with a working display; this is independent of whether C++ nodes build. No graph peers: check matching domain IDs and middleware setup.

## Small exercise

Draw a square with turtlesim, record the commands and explain which node publishes velocity commands.

## Self-check questions and answers

1. **Does ROS 2 require roscore?**

   No; the usual ROS 2 DDS discovery model does not use ROS 1 roscore.

2. **What does sourcing an overlay do?**

   It makes that workspace's installed packages discoverable above the underlay.

3. **Is an installed turtlesim package proof of a completed exercise?**

   No. The GUI and commands must actually be exercised and recorded.

## References

See [official sources](../../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.
