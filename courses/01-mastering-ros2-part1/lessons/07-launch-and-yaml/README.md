# Launch files and YAML configuration

## Completion status

**Planned**. Launch/config files were absent. The original CMake is valid for its current executables; missing future install rules are not a current build defect.

Scope and actual tests: [verification report](../../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Describe multi-node launch.
- Match YAML node keys to actual node names.
- Install launch and config assets.

## Explanation and robot analogy

A launch description starts and configures processes together; YAML stores readable parameter values. For a robot, one launch entry can start a sensor, a controller and diagnostics consistently. A YAML file does not create a parameter by itself: the target node still needs suitable parameter declarations.

## Terminology

Launch description: process/configuration plan. Node action: launch entry for a ROS node. ros__parameters: YAML map of parameters. Package share directory: installed location for non-executable assets.

## Code and evidence links

- [CMake file requiring future asset install rules](../../ros2_ws/src/master_ros2_pkg/CMakeLists.txt)
- [current node name](../../ros2_ws/src/master_ros2_pkg/src/custom_publisher.cpp)

Example YAML for future work (not an existing configuration file):

```yaml
custom_publisher:
  ros__parameters:
    robot_speed: 0.5
```

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Planned, not runnable until files and parameter support are added:
# ros2 launch master_ros2_pkg demo.launch.py
# ros2 run master_ros2_pkg custom_publisher --ros-args --params-file robot_params.yaml
# Current valid inspection:
ros2 pkg prefix master_ros2_pkg
```

## Expected or observed results

Example only: a future launch should start both custom nodes and load robot_speed. No launch/ or config/ directories exist in the copied packages, and no such behavior was tested.

## Common errors and fixes

Launch file not found: add install(DIRECTORY launch config DESTINATION share/${PROJECT_NAME}) only after those directories exist, and rebuild. YAML ignored: match the node name or a deliberate wildcard. Missing parameter: complete lesson 6 first.

## Small exercise

Create robot_params.yaml and a two-node Python launch file as a new extension. Declare launch/launch_ros runtime dependencies, install the files, and verify ros2 param get after launch.

## Self-check questions and answers

1. **Why install YAML?**

   An installed package should find configuration without relying on the source checkout.

2. **What YAML key contains parameter values?**

   ros__parameters under the matching node key.

3. **Does launch replace compilation?**

   No; C++ targets and interfaces still need to be built.

## References

See [official sources](../../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.
