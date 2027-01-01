# Executors, callback groups and lifecycle

## Completion status

**Planned**. Basic spin exists; executor comparisons, callback-group experiments and managed lifecycle implementation remain planned.

Scope and actual tests: [verification report](../../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Explain how an executor schedules callbacks.
- Compare single- and multi-threaded execution.
- Outline managed lifecycle transitions.

## Explanation and robot analogy

The original rclcpp::spin examples use a single-threaded executor. A slow callback can delay other callbacks. A multi-threaded executor can run eligible callbacks concurrently, but mutually exclusive callback groups and shared-state safety still matter. A managed lifecycle node separates configuration, activation and cleanup. A robot camera can configure its driver before it starts streaming.

## Terminology

Executor: schedules ready callbacks. Callback group: concurrency rules for related callbacks. Mutually exclusive: one callback at a time in that group. Reentrant: overlapping callbacks permitted. Lifecycle: explicit state/transition model for managed nodes.

## Code and evidence links

- [current simple spin call](../../ros2_ws/src/master_ros2_pkg/src/publisher_node.cpp)
- [current dependencies](../../ros2_ws/src/master_ros2_pkg/package.xml)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# The original nodes are ordinary nodes, not lifecycle nodes.
# Commands below are for a future managed node after implementation:
ros2 lifecycle nodes
# ros2 lifecycle get /managed_robot
# ros2 lifecycle set /managed_robot configure
# ros2 lifecycle set /managed_robot activate
# ros2 lifecycle set /managed_robot deactivate
# ros2 lifecycle set /managed_robot cleanup
```

## Expected or observed results

Example only: a future managed node moves unconfigured -> inactive after configure, then inactive -> active after activate. No managed node or concurrency benchmark exists in the learner source. The lifecycle demo package was not installed locally.

## Common errors and fixes

Multi-threaded executor shows no speedup: default mutually exclusive grouping may serialize callbacks. Race conditions: protect shared state and design callback ownership. Transition rejected: check the current lifecycle state and transition callback result.

## Small exercise

Add two timers with one deliberately slow callback. Record single-threaded behavior, then introduce separate groups with a multi-threaded executor and measure delays. Separately add a lifecycle node with rclcpp_lifecycle, testing configure/activate/deactivate/cleanup.

## Self-check questions and answers

1. **Does MultiThreadedExecutor make every callback concurrent?**

   No; group rules and available work still constrain scheduling.

2. **Is every rclcpp::Node a managed lifecycle node?**

   No; lifecycle behavior uses a specialized node and explicit transitions.

3. **Why deactivate before cleanup?**

   The state machine separates stopping active behavior from releasing configured resources.

## References

See [official sources](../../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.
