# RViz2 visualization

## Status

**Historically verified for tool startup; final rendering/motion Blocked by unavailable visual evidence**. Part 2 Module 1 remains in progress. See [evidence register](../../evidence/README.md).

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

[Official ROS 2, URDF, Xacro, publishers, RViz2, TF2 and course sources](../../../../../../resources/references.md). These are original notes, not copied course prose or diagrams.
