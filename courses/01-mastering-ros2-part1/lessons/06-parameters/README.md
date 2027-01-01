# Parameters

## Completion status

**Planned**. No robot_speed declaration, parameter callback or runtime experiment was found in the original source.

Scope and actual tests: [verification report](../../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Declare and read robot_speed.
- Set a parameter at runtime.
- Apply validation and handle updates.

## Explanation and robot analogy

Parameters are named configuration values owned by a node. Declaring robot_speed sets its type/default and makes its intent explicit. A delivery robot might use a speed limit parameter, but changing the configuration is not the same as sending motor commands. Reading a parameter once during startup does not automatically update a cached variable later.

## Terminology

Declaration: register a typed parameter. Retrieval: read its value. Runtime update: request a new value. Validation callback: accept or reject a change. Descriptor: metadata such as description and ranges.

## Code and evidence links

- [existing node to extend](../../ros2_ws/src/master_ros2_pkg/src/custom_publisher.cpp)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Planned exercise: first add declaration of robot_speed to a new follow-on node.
# Run that node, then inspect and update its parameter:
ros2 param list /custom_publisher
ros2 param get /custom_publisher robot_speed
ros2 param set /custom_publisher robot_speed 0.5
ros2 param dump /custom_publisher
```

## Expected or observed results

Example only: after implementing a double robot_speed parameter, get might return Double value is: 0.5. In the original source robot_speed is not declared, so get/set will fail for that name; the exercise is not yet implemented.

## Common errors and fixes

Parameter not declared: add declare_parameter<double>("robot_speed", 0.2). Changed value but unchanged behavior: update the cached state through a validated callback or read when needed. Wrong type: use a value matching the declared type.

## Small exercise

Add robot_speed as a new extension, reject negative values, log accepted updates, and verify a rejected value leaves the previous setting intact.

## Self-check questions and answers

1. **Can one node own another node's parameter directly?**

   Parameters belong to a node; other nodes use its parameter services.

2. **Does setting a parameter update a startup-only local copy?**

   No; code must respond to updates or retrieve the value again.

3. **Why validate speed?**

   Invalid configuration must be rejected before application logic uses it.

## References

See [official sources](../../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.
