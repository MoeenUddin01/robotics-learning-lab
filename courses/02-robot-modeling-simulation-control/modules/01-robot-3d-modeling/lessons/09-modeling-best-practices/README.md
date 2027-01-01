# Modeling best practices

## Status

**Studied; production packaging and simulation Planned**. Part 2 Module 1 remains in progress. See [evidence register](../../evidence/README.md).

## Learning objectives

- Choose explicit frames and units.
- Plan maintainable description packages.
- Validate changes at the right level.

## Explanation and real-robot analogy

Start from a dimensioned sketch, choose consistent axes/units and name links and joints clearly. Build one valid rooted tree and validate frequently. Inspect both geometry and TF: a shape can look plausible while its frame or joint axis is wrong. Set realistic limits and separately review collision and inertial properties before physics integration.

A maintainable robot description resembles a well-labeled toolbox: source descriptions, meshes, configuration and startup instructions each have a clear place. A conventional robot_name_description package may contain urdf/, meshes/, launch/, config/, rviz/, package.xml and CMakeLists.txt when using ament_cmake. Only create directories and install rules for assets that actually exist.

As repeated components grow, Xacro can keep left/right geometry and related dimensions consistent. Simplify collision geometry where appropriate and retain accurate mass properties for dynamics. Mesh detail that improves appearance may slow collision checking without improving the answer.

Our current model is intentionally a standalone learning file. There is no rrbot_description package, reusable launch file, saved RViz configuration, CAD export or simulator/controller integration in this migration. A future package can place the canonical source under a course-level ros2_ws/src/rrbot_description and update links deliberately; do not maintain duplicate authoritative URDF copies.

The course points toward URDF tutorials and editor/IDE preview tools. Those are optional aids, not evidence that a particular extension is installed. RViz verifies rendering, a parser verifies a tree, headless checks verify scoped data flow, and physics tests verify a different set of properties. Use each as evidence for its actual scope.

## Key terminology

Description package: reusable installed robot assets. Canonical file: one source of truth. Collision approximation: simplified shape for checking. Validation layer: the specific property a check establishes.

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
check_urdf "$MODEL"
# New headless data-flow check:
ROS_LOG_DIR=/tmp/rrbot-test-logs python scripts/smoke-test-rrbot.py
# No package build, Xacro expansion or simulator launch is implemented here.
```

## Observed or expected results

The current standalone model and headless data flow are verified. Description packaging, reusable launch/RViz assets, collision/inertia and simulation/control remain Planned.

## Common errors and fixes

Duplicate source copies drift: link lessons to one canonical model. Install rules reference nonexistent folders: add rules only when assets exist. Parser success treated as physical validity: add property-specific tests.

## Exercise

Draft a future rrbot_description package layout and acceptance checklist, but implement it only as a separate follow-on change after completing visual verification.

## Self-check questions with answers

1. **Why use a description package later?**

   It makes model assets discoverable and reusable through a standard installed package.

2. **Should every project start with all conventional directories?**

   No; add useful directories when real assets exist.

3. **What remains before physics simulation?**

   At least deliberate collision/inertia and simulator integration, with tests appropriate to the chosen engine.

## References

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.
