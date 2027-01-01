# Joints, limits and kinematic trees

## Status

**Studied; RRBot revolute/fixed tree Verified in repo**. Part 2 Module 1 remains in progress. See [evidence register](../../evidence/README.md).

## Learning objectives

- Compare all six URDF joint types.
- Interpret joint origins, axes and limits.
- Distinguish forward and inverse kinematics.

## Explanation and real-robot analogy

A joint specifies a named relationship from a parent link to a child link. Its origin xyz/rpy defines the joint frame relative to the parent at zero joint position. The axis is expressed in the joint frame. A parent's motion changes the poses of its descendants; changing a child joint does not move its ancestors.

A fixed camera bracket, an elbow hinge, a continuously rotating wheel and a linear actuator illustrate why one joint type cannot describe every mechanism. Floating and planar joints describe broader freedoms conceptually, but support in each downstream tool must be checked; a valid URDF type is not a guarantee that every publisher or simulator implements it.

| Type | DOF | Motion | Robotics example |
| --- | --- | --- | --- |
| Fixed | 0 | No relative motion | Camera bracket |
| Revolute | 1 | Rotation within position bounds | Elbow |
| Continuous | 1 | Rotation without position bounds | Wheel |
| Prismatic | 1 | Translation along an axis within bounds | Linear actuator |
| Floating | 6 | Three translations and three rotations | Free body |
| Planar | 3 | Two translations in a plane plus rotation normal to it | Planar base model |

```mermaid
flowchart LR
  F[Fixed: no motion] --- A[Parent and child rigid]
  R[Revolute] --> RB[Angle bounded]
  C[Continuous] --> CB[Angle unbounded]
  P[Prismatic] --> PB[Travel along axis]
  FL[Floating] --> FB[XYZ plus three rotations]
  PL[Planar] --> PLB[Two translations plus normal rotation]
```

For revolute motion, lower/upper are radians, velocity is rad/s and effort is torque in Nm. For prismatic motion, position is metres, velocity m/s and effort force in N. Continuous means no position bounds; it may still specify effort/velocity limits. Optional dynamics damping/friction describes resistance parameters, whose interpretation depends on the consumer. Their usual rotational damping units are Nm s/rad and friction torque Nm; translational equivalents are N s/m and N.

RRBot uses Y-axis vectors 0 1 0 for both moving joints, limits -3.14 to 3.14 rad, effort 10 Nm and velocity 2 rad/s. These metadata values are not motor commands or proof that a physical actuator respects them. Forward kinematics maps joint positions to link poses; inverse kinematics seeks joint positions for a requested pose, possibly with no solution or several solutions.

## Key terminology

Parent/child: directed tree relationship. Joint origin: zero-position pose relative to parent. Axis: local motion direction. Forward kinematics: angles to pose. Inverse kinematics: target pose to configurations.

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
# New headless forward-kinematics verification:
ROS_LOG_DIR=/tmp/rrbot-test-logs python scripts/smoke-test-rrbot.py
```

## Observed or expected results

Observed: at q=(0,0), world -> link3 origin is (0,0,1.2) m. At q=(0.5,-0.25), it is approximately (0.479426,0,1.077583) m. Only fixed/revolute behavior was exercised; other types remain theory.

## Common errors and fixes

Unexpected rotation axis: inspect the axis in the joint frame, including origin rpy. Revolute parser error: supply required limit values. Multiple root links or a cycle: repair the tree rather than hiding the parser error.

## Exercise

Predict the effect of changing joint2 axis to X on a separate copy. Validate before visual comparison and leave the canonical migration untouched.

## Self-check questions with answers

1. **Why does joint1 affect link3?**

   Link3 is downstream of joint1 in the kinematic chain.

2. **Does continuous mean unlimited torque?**

   No; it means unbounded position angle, not unbounded effort or velocity.

3. **Is link3 origin the visible arm tip?**

   No; the last one-metre visual extends beyond the link3 origin.

## References

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.
