# Part 2 Module 1 complete revision notes

Working with Robot 3D Modeling in ROS 2 | Reviewed 2027-01-01 | In progress

These are original editable revision notes. The nine study headings are personal organization, not official course sublesson names. The existing original PDF remains unchanged; current evidence lives in the register. A complete set of notes does not mean the module is complete.

## Evidence boundary

The RRBot is a faithful standalone URDF migration. Validation and a new headless description/joint-state/TF test passed. Historical build timings and GUI startup come from the learner's account. Final RViz rendering/slider motion is still pending. Xacro implementation, CAD export, a description package/launch, collision/inertia and physics/control remain planned.

## Source and navigation

[Canonical model](../practicals/01-simple-rrbot/simple_rrbot.urdf), [dimensioned diagrams](../practicals/01-simple-rrbot/README.md), [evidence](../evidence/README.md), [practical index](practical-index.md), [historical native setup](../troubleshooting/native-jazzy-source-build.md), [three-terminal workflow](../practicals/03-rviz2-and-joint-state-publisher/README.md).


# Robot modeling fundamentals

## Status

**Studied**. Part 2 Module 1 remains in progress. See [evidence register](../evidence/README.md).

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

- [Canonical standalone RRBot URDF](../practicals/01-simple-rrbot/simple_rrbot.urdf)
- [Historical versus new verification](../evidence/README.md)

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

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.


# CAD tools and export

## Status

**Studied**. Part 2 Module 1 remains in progress. See [evidence register](../evidence/README.md).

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

- [Canonical standalone RRBot URDF](../practicals/01-simple-rrbot/simple_rrbot.urdf)
- [Historical versus new verification](../evidence/README.md)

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

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.


# URDF and Xacro fundamentals

## Status

**Studied; URDF inspection Verified in repo; Xacro Planned**. Part 2 Module 1 remains in progress. See [evidence register](../evidence/README.md).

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

- [Canonical standalone RRBot URDF](../practicals/01-simple-rrbot/simple_rrbot.urdf)
- [Historical versus new verification](../evidence/README.md)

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

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.


# Links, geometry and physical properties

## Status

**Verified in repo for visual-only geometry; collision/inertia Planned**. Part 2 Module 1 remains in progress. See [evidence register](../evidence/README.md).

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

- [Canonical standalone RRBot URDF](../practicals/01-simple-rrbot/simple_rrbot.urdf)
- [Historical versus new verification](../evidence/README.md)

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

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.


# Joints, limits and kinematic trees

## Status

**Studied; RRBot revolute/fixed tree Verified in repo**. Part 2 Module 1 remains in progress. See [evidence register](../evidence/README.md).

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

- [Canonical standalone RRBot URDF](../practicals/01-simple-rrbot/simple_rrbot.urdf)
- [Historical versus new verification](../evidence/README.md)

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

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.


# RRBot model and validation

## Status

**Verified in repo**. Part 2 Module 1 remains in progress. See [evidence register](../evidence/README.md).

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

- [Canonical standalone RRBot URDF](../practicals/01-simple-rrbot/simple_rrbot.urdf)
- [Historical versus new verification](../evidence/README.md)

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

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.


# RViz2 visualization

## Status

**Historically verified for tool startup; final rendering/motion Blocked by unavailable visual evidence**. Part 2 Module 1 remains in progress. See [evidence register](../evidence/README.md).

## Learning objectives

- Start the real three-terminal workflow.
- Configure the fixed frame and RobotModel topic.
- Separate startup evidence from a completed visual test.

## Explanation and real-robot analogy

RViz2 displays ROS data and geometry relative to a chosen fixed frame. Here that frame is world because it is the root in the URDF. Choosing map without a map transform creates a frame error. Adding a RobotModel display and selecting the description topic supplies geometry; TF supplies where the links belong.

A useful analogy is a stage: the URDF describes the props, TF tells the stage manager where to put them, and RViz draws the scene. The stage drawing does not compute gravity or drive motors. The Joint State Publisher GUI is a separate slider interface, not the 3D renderer.

User-supplied history confirms that the slider GUI detected joint1 and joint2, RViz opened, the initial map error was changed to world, and RobotModel/description topic were selected. The final full-window robot appearance and response to sliders were not confirmed. No new GUI session or screenshot was captured in this integration.

The three-terminal file-argument workflow is documented in the practical. The installed robot_state_publisher accepts that argument as a deprecated compatibility fallback, verified in the new headless test. The standard ROS 2 approach is to pass the URDF string as the robot_description parameter; a future launch file should do that deliberately. No launch file is being invented here.

The course also mentions urdf_tutorial/display.launch.py as an alternative. urdf_tutorial is not installed locally, so no uninspected launch command is presented as runnable.

## Key terminology

Fixed frame: reference for display coordinates. RobotModel: RViz display of URDF geometry. Alpha: opacity. Transient Local: retained data for compatible late subscribers. Visual evidence: actual observed rendering.

## Actual source and evidence

- [Canonical standalone RRBot URDF](../practicals/01-simple-rrbot/simple_rrbot.urdf)
- [Historical versus new verification](../evidence/README.md)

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
# Terminal 1: use the canonical repository model
ros2 run robot_state_publisher robot_state_publisher "$MODEL"
# Terminal 2: source venv/base there too
ros2 run joint_state_publisher_gui joint_state_publisher_gui
# Terminal 3: source venv/base there too
rviz2
```

## Observed or expected results

Historical startup is user-reported. Expected, not newly observed: after setting Fixed Frame world, adding RobotModel, selecting /robot_description with Reliable + Transient Local, enabling visuals and Alpha 1, the arm should appear and follow the sliders.

## Common errors and fixes

No map frame: select world. Blank model: inspect description topic, compatible durability, TF, visibility, alpha and camera view. Qt import fails: diagnose interpreter paths first; do not automatically alter the venv.

## Exercise

Complete the visual checklist in practical 03 and record whether each joint moves the expected descendants. Add a TF display only as a new exercise.

## Self-check questions with answers

1. **Why world rather than map?**

   world is the actual root frame in this model; no map transform was provided.

2. **Does opening RViz prove the robot rendered?**

   No. The geometry and movement must be observed separately.

3. **Was the final visual check rerun now?**

   No; it remains pending.

## References

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.


# Robot State Publisher and TF data flow

## Status

**Verified in repo for headless data flow; GUI TF display Planned**. Part 2 Module 1 remains in progress. See [evidence register](../evidence/README.md).

## Learning objectives

- Trace description and transform streams separately.
- Read JointState fields.
- Verify a composed transform at known angles.

## Explanation and real-robot analogy

Robot State Publisher reads the URDF, publishes robot_description, and computes link transforms using joint positions. Joint State Publisher (or its GUI) receives the description and supplies joint positions on the plural /joint_states topic. RViz needs both the model and TF; it is misleading to draw these as a single linear message chain.

The description publisher in the inspected standard setup offers a reliable, transient-local String topic. Fixed joints are broadcast on /tf_static, while moving joint transforms are published on /tf. A late subscriber needs suitable durability to retrieve retained description/static transform data.

sensor_msgs/msg/JointState contains a header timestamp plus name, position, velocity and effort arrays. Names identify which joints the values belong to. Some arrays may be empty when those measurements are not supplied. A GUI position is an input for visualization, not measured hardware feedback or a motor torque command.

Think of a stage map sent once plus live hinge angle updates sent repeatedly. Forward kinematics combines both. The new follow-on headless test starts the actual installed state publishers on a separate domain and checks data without opening a window. It verified a retained description matching the copied file, the two expected joint positions and composed world-to-link3 transforms at zero and nonzero angles.

At q1=0.5 and q2=-0.25 radians, link3's origin depends on q1 because joint2 lies one metre along link2. q2 changes link3's orientation and its visual tip, not the location of its own hinge frame. The new test checks translation against (sin(q1),0,0.2+cos(q1)) and rotation about Y by q1+q2.

```mermaid
flowchart LR
  U[URDF file] --> R[Robot State Publisher]
  R -->|/robot_description| J[Joint State Publisher GUI]
  J -->|/joint_states| R
  R -->|/robot_description| V[RViz2]
  R -->|/tf and /tf_static| V
```


## Key terminology

TF: timestamped coordinate-frame transforms. /tf_static: fixed transforms. /tf: changing transforms. Forward kinematics: joint values to frame poses. Header: time/frame metadata.

## Actual source and evidence

- [Canonical standalone RRBot URDF](../practicals/01-simple-rrbot/simple_rrbot.urdf)
- [Historical versus new verification](../evidence/README.md)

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
# New automated verification, with automatic process cleanup:
ROS_LOG_DIR=/tmp/rrbot-test-logs python scripts/smoke-test-rrbot.py
# Manual follow-on diagnostics while the three-terminal workflow runs:
ros2 topic info /robot_description -v
ros2 topic echo /robot_description --qos-durability transient_local --once
ros2 topic echo /joint_states --once
ros2 run tf2_ros tf2_echo world single_rrbot_link3
```

## Observed or expected results

Observed in the new automated test: link3 xyz=(0,0,1.2) at zero and approximately (0.479426,0,1.077583) at (0.5,-0.25). The separate CLI topic echo, tf2_echo and RViz TF-display exercises were not run; do not treat the automated check as a transcript of those commands.

## Common errors and fixes

No dynamic transform: confirm joint names match and /joint_states arrives. Late subscriber misses description: request transient-local durability. Wrong composed pose: distinguish the last joint frame from the distal visual tip.

## Exercise

Run tf2_echo manually while moving one slider, recording the exact joint value and which translation/orientation components change. This remains a planned manual diagnostic.

## Self-check questions with answers

1. **Which node computes link transforms?**

   Robot State Publisher.

2. **Which topic carries joint angles?**

   /joint_states, plural.

3. **Why two streams into RViz?**

   Geometry comes from the description; poses come from TF.

4. **Does the automated test prove slider movement?**

   No; it uses the non-GUI joint publisher at fixed test configurations.

## References

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.


# Modeling best practices

## Status

**Studied; production packaging and simulation Planned**. Part 2 Module 1 remains in progress. See [evidence register](../evidence/README.md).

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

- [Canonical standalone RRBot URDF](../practicals/01-simple-rrbot/simple_rrbot.urdf)
- [Historical versus new verification](../evidence/README.md)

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

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.


# Revision practice plan

All edits below are new planned exercises; use temporary copies and preserve the canonical migration.

1. Regenerate the tree and explain what parsing does not prove (graph generation was newly exercised during integration).
2. Change one joint axis and predict how its child moves.
3. Set limits to approximately plus/minus 90 degrees and verify the slider range manually.
4. Change arm length, visual center and downstream joint origin together.
5. Inspect joint_states and tf2_echo while moving sliders.
6. Add a TF display and save a reusable RViz config.
7. Later create parameterized Xacro and a description package with a tested launch file.
8. Later add separate collision/inertia and validate before physics simulation.

A passing parser, an observed TF and a rendered model each establish different things. Record the exact command, configuration and limitation before promoting any task's status.
