# C++ publishers, subscribers and timers

## Completion status

**Verified**. Both original C++ executables built and their communication was verified. No production timing claim is made.

Scope and actual tests: [verification report](../../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Trace construction, spinning and shutdown.
- Explain a timer callback.
- Understand shared ownership of ROS entities.

## Explanation and robot analogy

Both classes inherit from rclcpp::Node. The publisher keeps its publisher and wall timer as members so they remain alive. Every one second the timer prepares a String and publishes it. rclcpp::spin dispatches callbacks until shutdown. Think of a robot heartbeat: a periodic task reports health while other nodes react when a message arrives.

## Terminology

rclcpp: ROS 2 C++ client library. Callback: function run for an event. Wall timer: periodic callback based on wall/steady timing. SharedPtr: shared ownership that retains an entity.

## Code and evidence links

- [timer-driven publisher](../../ros2_ws/src/master_ros2_pkg/src/publisher_node.cpp)
- [callback subscriber](../../ros2_ws/src/master_ros2_pkg/src/subscriber_node.cpp)
- [executable targets](../../ros2_ws/src/master_ros2_pkg/CMakeLists.txt)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Build first, then source the repository overlay again.
# Terminal 1
ros2 run master_ros2_pkg publisher_node
# Terminal 2, independently sourced
ros2 run master_ros2_pkg subscriber_node
# Automated bounded check from repository root:
python scripts/smoke-test.py
```

## Expected or observed results

Observed receipt: Received: Hello from my C++ ROS 2 publisher! The source uses a 1s wall timer. The test checks receipt, not precise real-time timing or a guaranteed frequency.

## Common errors and fixes

Undefined references at link time: inspect ament_target_dependencies. Executable absent: inspect install(TARGETS ... DESTINATION lib/${PROJECT_NAME}) and rebuild. Callback never runs: keep entities alive and spin the node.

## Small exercise

In a new follow-on change, add an incrementing sequence value to the standard string and measure approximate topic frequency. Preserve the original migration manifest.

## Self-check questions and answers

1. **Why retain timer_ as a member?**

   Destroying it would stop the timer callback.

2. **What does spin do?**

   It lets an executor wait for and dispatch callbacks.

3. **Does a 1s timer guarantee a hard real-time deadline?**

   No; scheduling, callback duration and system load affect actual execution.

## References

See [official sources](../../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.
