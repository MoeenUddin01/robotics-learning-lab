# Custom message interfaces

## Completion status

**Verified**. Schema generation, C++ compilation and Hello Robot / 42 communication verified on 2027-01-01.

Scope and actual tests: [verification report](../../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Explain interface generation.
- Use an interface package from a C++ package.
- Check the exact schema and payload.

## Explanation and robot analogy

The interface package owns CustomMsg.msg, while the node package consumes the generated C++ type. This keeps the data contract reusable without coupling it to one node implementation. A robot might share a status label and an integer code; these fields provide structure instead of embedding everything in one string. The current values are a learning payload, not an established robot protocol.

## Terminology

rosidl: ROS interface generation tooling. Schema: field names and types. Generated header: compiler output from the interface. Interface package: package holding reusable message/service/action definitions.

## Code and evidence links

- [CustomMsg schema](../../ros2_ws/src/master_ros2_interface/msg/CustomMsg.msg)
- [interface CMake](../../ros2_ws/src/master_ros2_interface/CMakeLists.txt)
- [custom publisher](../../ros2_ws/src/master_ros2_pkg/src/custom_publisher.cpp)
- [custom subscriber](../../ros2_ws/src/master_ros2_pkg/src/custom_subscriber.cpp)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
ros2 interface show master_ros2_interface/msg/CustomMsg
# Terminal 1
ros2 run master_ros2_pkg custom_publisher
# Terminal 2
ros2 run master_ros2_pkg custom_subscriber
# Optional inspection while publisher runs:
ros2 topic echo /custom_topic master_ros2_interface/msg/CustomMsg --once
```

## Expected or observed results

The schema is string data followed by int32 number. Observed subscriber content: Received: Hello Robot, 42. CLI YAML formatting is an example only; its fields should be data: Hello Robot and number: 42.

## Common errors and fixes

Header not found: build the interface first with --packages-up-to master_ros2_pkg. Old schema after editing: rebuild all consumers and re-source the overlay. Invalid message type: check interface package name, generation and environment.

## Small exercise

As an explicitly new extension, add a timestamp with builtin_interfaces/Time, declare its dependency, rebuild both packages and explain why old consumers must be rebuilt.

## Self-check questions and answers

1. **Why a separate package?**

   Other nodes can depend on the data contract without depending on the example executables.

2. **What is the generated include name?**

   master_ros2_interface/msg/custom_msg.hpp.

3. **What are the original fields?**

   string data and int32 number.

## References

See [official sources](../../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.
