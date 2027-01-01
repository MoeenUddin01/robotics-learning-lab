# Links, geometry and physical properties

## Status

**Verified in repo for visual-only geometry; collision/inertia Planned**. Part 2 Module 1 remains in progress. See [evidence register](../../evidence/README.md).

## Learning objectives

- Separate link frames from visual origins.
- Explain visual, collision and inertial roles.
- Use SI units consistently.

## Explanation and real-robot analogy

A link can contain visual, collision and inertial information. A visual has geometry, an optional origin and appearance/material. Primitive box, sphere and cylinder shapes are useful learning tools; meshes add detailed surfaces. Collision geometry can be a simpler approximation chosen for collision checking. Inertial data provides mass, center of mass and an inertia tensor for dynamics.

Think of a robot forearm: the frame may sit at its elbow hinge, the visible cover is centered farther along the arm, the collision model may be a simple capsule, and the center of mass may lie elsewhere. These are distinct choices, even when an early sketch puts them in the same place.

In RRBot, the base box measures 0.3 x 0.3 x 0.2 m and is centered at the link1 frame, which is 0.1 m above world. The box therefore spans world Z=0 to Z=0.2 at zero pose. Each arm box is 0.1 x 0.1 x 1.0 m. Its visual center is 0.5 m along local Z from the link frame, so it extends from local Z=0 to Z=1.

The geometry origin moves the shape relative to the link frame; it does not move the next joint. Changing arm length needs coordinated changes to geometry, visual center and the next joint's origin. The actual model has no collision, inertial, transmission, ros2_control or sensor elements.

Lengths are metres, angles radians, mass kilograms and inertia entries kg m². Do not insert guessed inertia numbers merely to silence a simulator warning; physically plausible positive inertia and consistent units matter.

## Key terminology

Visual: rendered shape. Collision: geometry for contact/collision computations. Inertial: mass distribution. Center of mass: balance point. Visual origin: pose of geometry relative to its link.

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
# Visual comparison is manual; see the RViz practical.
```

## Observed or expected results

Inspection confirms three box visuals and no collision/inertial entries. Parser success does not turn this file into a physics-ready robot.

## Common errors and fixes

Arm appears centered around the hinge: check visual origin 0 0 0.5. Gap at elbow after changing length: update joint2 origin as well. Simulator instability: parse success does not validate physical parameters.

## Exercise

On a separate planned test copy, change arm length to 0.8 m, visual offset to 0.4 m and the next joint offset consistently; predict the zero-pose end frame before testing.

## Self-check questions with answers

1. **Does visual origin move the link frame?**

   No; it positions the visual relative to that frame.

2. **Must collision geometry match every visual detail?**

   No; simpler faithful approximations often work better.

3. **Are mass and inertia implemented?**

   No. They remain future enhancements.

## References

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.
