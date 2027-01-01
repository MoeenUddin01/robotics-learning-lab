# Actions, feedback and cancellation

## Completion status

**Planned**. Only interface availability was verified. Learner action server/client, feedback and cancellation remain planned.

Scope and actual tests: [verification report](../../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Identify goal, feedback and result.
- Distinguish cancellation requests from confirmed cancellation.
- Inspect the installed Fibonacci interface.

## Explanation and robot analogy

Actions represent work that takes time and can report progress. A navigation client sends a destination, receives progress and later gets a result. It may request cancellation, but the server must accept and handle it. An action uses multiple communication endpoints; it is not just a single topic.

## Terminology

Goal: requested work. Feedback: intermediate progress. Result: final payload. Status: accepted, executing, succeeded, aborted or canceled state. Goal handle: object managing one goal's lifecycle.

## Code and evidence links

- [current package manifest, without rclcpp_action](../../ros2_ws/src/master_ros2_pkg/package.xml)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Installed interface inspection (verified locally):
ros2 interface show example_interfaces/action/Fibonacci
# Once a future /fibonacci server is running:
ros2 action list -t
# Planned CLI invocation; no server exists in this learner package:
# ros2 action send_goal /fibonacci example_interfaces/action/Fibonacci "{order: 5}" --feedback
```

## Expected or observed results

The inspected local type contains int32 order in the goal, int32[] sequence in the result and int32[] sequence in feedback. A future server might report a growing sequence; exact length conventions must match its implementation. No action goal/feedback/result/cancellation smoke test ran: action_tutorials_cpp is not installed and no learner server exists.

## Common errors and fixes

Type not found on another installation: inspect ros2 interface list; some tutorial versions use action_tutorials_interfaces/action/Fibonacci instead. Waiting for server: verify /fibonacci exists. Cancel request not honored: implement the server cancellation path; a client request alone is insufficient.

## Small exercise

Build a Fibonacci action server as a new extension using the locally available interface, add rclcpp_action and example_interfaces dependencies, and test success, invalid goal rejection and cancellation. Add a C++ client only as clearly labeled new work.

## Self-check questions and answers

1. **How does feedback differ from the result?**

   Feedback is progress while work runs; the result is final.

2. **Does requesting cancellation guarantee it?**

   No; the server must accept and complete the cancellation transition.

3. **Which Fibonacci package was found locally?**

   example_interfaces/action/Fibonacci; always inspect another environment rather than assuming.

## References

See [official sources](../../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.
