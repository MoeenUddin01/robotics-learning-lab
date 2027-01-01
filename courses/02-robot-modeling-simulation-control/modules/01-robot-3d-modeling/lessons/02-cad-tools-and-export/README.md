# CAD tools and export

## Status

**Studied**. Part 2 Module 1 remains in progress. See [evidence register](../../evidence/README.md).

## Learning objectives

- Compare CAD assemblies and manually authored URDF.
- Explain mesh exchange formats.
- Plan origins and axes before export.

## Explanation and real-robot analogy

Fusion 360, SolidWorks and CATIA are examples of CAD tools for parametric geometry and assemblies. Parameters constrain dimensions, while assembly relationships describe how parts fit together. Accurate geometry and material definitions can support mass/inertia estimates, but exported values still need checking. These tools are discussed as theory; no installation, license, pricing, platform support or successful export is claimed here.

STL typically carries triangulated surface geometry without a reliable standard unit field. OBJ describes polygonal geometry and can reference appearance/material information. STEP is an engineering exchange format for richer CAD geometry and assembly information; it is not itself a URDF mesh reference in the usual visualization workflow. Verify exporter units, scale, frame conventions and supported mesh formats rather than treating all exports as interchangeable.

Exporting a mesh does not define a robot's joint tree, motion axes, limits or physical properties. A CAD-to-URDF exporter can assist, but its output needs review. A sensible pipeline is CAD assembly -> check origins and axes -> export appropriate meshes -> create URDF/Xacro -> parse and validate -> visualize -> add simulation/control integration if needed.

A manually authored primitive RRBot is like a dimensioned wooden mock-up: simple enough to understand each coordinate. A CAD assembly can give realistic appearance but adds mesh management and conversion complexity. Keep collision geometry simpler than decorative visual geometry when appropriate.

Gazebo, MuJoCo, Webots, NVIDIA Isaac Sim and CoppeliaSim are examples of simulators to study later. Listing them is not evidence that they were installed, used or integrated.

## Key terminology

Parametric design: geometry driven by dimensions/constraints. Assembly: related parts. Mesh: surface polygons. Exporter: conversion tool whose assumptions must be checked.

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
# No CAD exporter was run. Inspect the actual primitive model instead:
check_urdf "$MODEL"
```

## Observed or expected results

No CAD assets, meshes or export results were found in the inspected coursework roots. The current RRBot uses only boxes. CAD-to-URDF remains Planned as a practical.

## Common errors and fixes

Wrong scale: inspect units at export/import. Incorrect pivot: align CAD and URDF frame choices. Beautiful model with wrong joints: review the tree and axes independently of appearance.

## Exercise

Sketch the current RRBot assembly and annotate how each CAD part origin would map to a link and joint frame. Do not claim an export until a real file is inspected.

## Self-check questions with answers

1. **Does STL alone define joints?**

   No; a surface mesh does not define the robot motion contract.

2. **Why review an exporter result?**

   Units, axes, names, limits and mass properties can be wrong or unsupported.

3. **Was a CAD export performed in this repository?**

   No. This lesson is conceptual.

## References

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.
