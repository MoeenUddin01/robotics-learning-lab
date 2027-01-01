# Robot modeling fundamentals

## Status

**Studied**. Part 2 Module 1 remains in progress. See [evidence register](../../evidence/README.md).

## Learning objectives

- Distinguish geometric, kinematic and dynamic models.
- Explain links, joints and independent DOF.
- Separate visualization from physics simulation.

## Explanation and real-robot analogy

A robot model is a representation chosen to answer a question about a robot. Geometry describes shape and dimensions. Kinematics describes motion without forces. Dynamics adds mass, inertia, forces and torques. Control models describe how commands and feedback affect behavior; sensor/actuator models describe measurements and mechanisms; environment models describe the surroundings and interactions.

A model is like several maps of the same delivery robot: a shape map helps check door clearance, a motion map helps plan an arm reach, and a dynamic model helps choose motor torque. No single simplified model proves every property. Models support prototyping, hardware selection, navigation, planning, simulation and controller design when they contain the information each task needs.

A link is a rigid part or reference frame. A joint connects parent and child frames and defines relative motion. DOF counts independent motion variables, not links. The RRBot has two revolute joints plus one fixed joint, so it has two DOF. Its empty world link is a reference frame.

RViz2 renders geometry and ROS data at TF poses. It does not calculate gravity, contact forces or motor torque merely because a slider moves. A physics simulator needs additional physical properties and integration. The RRBot is currently visual-only.

Part 1's publisher/subscriber ideas now connect joint angle messages to forward kinematics and visualization. QoS matters for receiving retained robot descriptions. Parameters configure tools; a reusable launch file could automate startup later, but none was migrated.

## Key terminology

Geometry: shape. Kinematics: motion relationships. Dynamics: motion under forces. Frame: position/orientation reference. DOF: independent configuration variable.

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
```

## Observed or expected results

Observed model validation succeeds; that result checks a parseable tree, not a dynamic model. Conceptual coverage is Studied, not a completed physical simulation.

## Common errors and fixes

Confusing a displayed arm with a simulated robot: identify which component computes forces. Counting every joint as one DOF: fixed joints contribute zero. Treating a link frame as its visual center: inspect each origin.

## Exercise

List which data this RRBot would need for collision checking, gravity simulation and controller design. Label every missing property.

## Self-check questions with answers

1. **Why keep more than one model?**

   Different questions require different detail; visual geometry alone does not supply mass or dynamics.

2. **Does moving a slider apply torque?**

   No. The joint publisher supplies positions for visualization.

3. **How many DOF does this RRBot have?**

   Two, from the two independent revolute joints.

## References

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.
