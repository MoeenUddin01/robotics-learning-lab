# URDF and Xacro fundamentals

## Status

**Studied; URDF inspection Verified in repo; Xacro Planned**. Part 2 Module 1 remains in progress. See [evidence register](../../evidence/README.md).

## Learning objectives

- Expand URDF correctly.
- Identify robot, link and joint tags.
- Explain macro preprocessing without claiming a conversion.

## Explanation and real-robot analogy

URDF means Unified Robot Description Format. It is an XML-based description of links and joints in a rooted tree. The robot element gives the model a name; link elements define rigid bodies or frames; joint elements connect them. XML syntax and tree consistency are necessary but not sufficient for useful geometry or safe motion.

Xacro is an XML macro preprocessing language. Properties and parameters name repeated values, expressions compute related dimensions, macros describe reusable structures, and conditionals select variants. Processing Xacro produces ordinary URDF that downstream URDF tools can consume. A robot with mirrored left/right assemblies benefits from one consistent definition rather than copied XML that gradually diverges.

A useful analogy is a recipe template: the Xacro template accepts dimensions and options, while the expanded URDF is the concrete ingredient list handed to a parser. The source template and generated document serve different purposes.

Ordinary URDF represents a rooted tree of rigid links. It does not directly express a closed kinematic loop or a deformable body. Do not choose a format solely because it is familiar when the physical structure needs another representation or simulator-specific support.

Transmission descriptions, ros2_control elements and simulator/sensor extensions are later integration topics, not all core URDF tags. None exists in this visual-only model. Xacro was not discovered in the current package list; no .xacro file or conversion is present.

## Key terminology

URDF: Unified Robot Description Format. XML: structured markup. Xacro: XML macros. Expansion: producing a concrete URDF. Rooted tree: one root and one parent per other link.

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
# Planned only, after implementing a real Xacro file and installing xacro:
# xacro robot.urdf.xacro > expanded.urdf
```

## Observed or expected results

The real URDF contains robot, link, joint, visual, geometry, box, origin, parent, child, axis and limit elements. No Xacro execution occurred.

## Common errors and fixes

XML parses but URDF fails: inspect URDF-specific structure and references. Undefined Xacro property: check macro inputs before expansion. Closed chain cannot be modeled as an ordinary tree without a deliberate modeling approach.

## Exercise

Identify repeated arm geometry in the existing URDF. Design a macro interface on paper; keep implementation Planned until a .xacro file is created and expanded.

## Self-check questions with answers

1. **Does robot_state_publisher require a Xacro template?**

   It consumes a URDF description; Xacro must first be expanded.

2. **What are the three primary structural elements?**

   robot, link and joint.

3. **Can ordinary URDF directly represent every closed-loop mechanism?**

   No; its ordinary kinematic structure is a rooted tree.

## References

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.
