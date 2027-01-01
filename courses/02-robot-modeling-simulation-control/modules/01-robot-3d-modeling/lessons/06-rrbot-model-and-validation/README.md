# RRBot model and validation

## Status

**Verified in repo**. Part 2 Module 1 remains in progress. See [evidence register](../../evidence/README.md).

## Learning objectives

- Read the actual model rather than recreate it from memory.
- Validate the original and repository copy.
- Interpret the generated kinematic tree.

## Explanation and real-robot analogy

The canonical practical is an unchanged copy of the learner's standalone simple_rrbot.urdf. It names robot rrbot and contains world, single_rrbot_link1, single_rrbot_link2 and single_rrbot_link3. base_joint fixes link1 to world at Z=0.1 m; joint1 attaches link2 at link1 Z=0.1 m; joint2 attaches link3 at link2 Z=1.0 m. Both moving axes point along Y.

The two arm visuals each extend one metre from their own frame because their centers are at Z=0.5 m. At zero joint positions the shoulder frame is world Z=0.2, the elbow/link3 frame is Z=1.2, and the distal visual tip is Z=2.2. The tip is not a separately named TF frame. A measuring tape laid along the upright model is a useful analogy for separating frame locations from visual extents.

check_urdf parses the model and checks connectivity. It cannot tell whether the chosen dimensions match hardware, the axis matches an actual hinge or a joint can move safely. Hash equality proves a faithful file copy, not physical correctness.

The historical lesson introduced graph generation without a confirmed run. During this integration, the available urdf_to_graphiz tool generated a graph; Graphviz rendered an SVG. That is explicitly new follow-on evidence, not retroactive course completion.

```mermaid
flowchart TD
  W[world] -->|base_joint: fixed| B[single_rrbot_link1]
  B -->|joint1: revolute about Y| L2[single_rrbot_link2]
  L2 -->|joint2: revolute about Y| L3[single_rrbot_link3]
```


## Key terminology

Root: tree entry. Validator: parser/tree check. SHA-256: file identity fingerprint. Canonical source: one authoritative editable practical file. Graph: structural diagram rather than runtime screenshot.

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
# Compare against the original, if present on this machine:
cmp ~/robotics_ws/simple_rrbot.urdf "$MODEL"
# Graph reproduction commands are in the diagrams README.
```

## Observed or expected results

Both original and repository models parsed successfully with root world and a three-link descendant chain. Source hashes match. Graph generation succeeded with deprecation warnings for the historical graphiz command spelling/implicit output usage.

## Common errors and fixes

XML_ERROR_EMPTY_DOCUMENT: verify the exact file path, size and saved content. Duplicate link names: use unique identifiers. Validation succeeds but visual is wrong: inspect dimensions, origins and axes in RViz separately.

## Exercise

Generate the tree from the canonical copy in a temporary directory, then explain why parsing does not verify inertia or joint safety.

## Self-check questions with answers

1. **Was the original model overwritten?**

   No; it was read and copied unchanged.

2. **What does parser success establish?**

   The model parses and its link/joint tree is valid for the parser.

3. **Is the generated tree a runtime screenshot?**

   No; it is a diagram derived from the model.

## References

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.
