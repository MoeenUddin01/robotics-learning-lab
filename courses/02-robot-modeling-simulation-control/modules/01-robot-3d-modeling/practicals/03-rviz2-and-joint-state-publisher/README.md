# Practical 03 — RViz2 and Joint State Publisher GUI

**Historically verified**: user reports GUI/RViz startup, both detected joints, fixing the initial map-frame error and selecting RobotModel/topic. **Blocked for final visual verification**: no confirmed final full-window rendering or slider response was supplied, and no GUI session was rerun here. Package/import availability and headless data flow are separate new evidence.

Commands assume a fresh Bash terminal at the repository root. For this module source only the tools venv and native base (example local paths):

```bash
source ~/ros2-tools/bin/activate
source ~/ros2_jazzy/install/setup.bash
export MODEL="$PWD/courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/practicals/01-simple-rrbot/simple_rrbot.urdf"
```

Do not source the Part 1 overlay for this standalone model. No colcon package is needed to parse URDF. All participating terminals need matching domain configuration; automated checks use isolated domain 96 and temporary logs. GUI commands require a desktop/display and are manual practice unless explicitly recorded as verified.

## Three-terminal workflow

Keep all three running. Source the tools venv and native base in each shell. MODEL must be set in terminal 1 as above.

```bash
# Terminal 1, canonical repository copy:
ros2 run robot_state_publisher robot_state_publisher "$MODEL"
# Terminal 2:
ros2 run joint_state_publisher_gui joint_state_publisher_gui
# Terminal 3:
rviz2
```

The file-argument form was the historical workflow and worked in the new headless check. The installed node labels it a deprecated compatibility fallback. A future launch file should pass the URDF string through robot_description after testing that implementation; no custom launch file exists yet.

## Manual acceptance checklist — still pending

- [ ] Keep all three processes running; set Global Options -> Fixed Frame to world.
- [ ] Add -> By display type -> rviz_default_plugins -> RobotModel.
- [ ] Set Description Source to Topic and Description Topic to /robot_description.
- [ ] Set Reliability to Reliable and Durability to Transient Local.
- [ ] Enable visuals, Alpha 1, and adjust camera/zoom until the full model is visible.
- [ ] Move joint1 and confirm link2/link3 follow; move joint2 and confirm only its descendants move.
- [ ] As a new follow-on exercise, add a TF display and save a reusable RViz config.

Expected behavior above is not a captured result. Stop each owned process with Ctrl+C afterward. No physical motor is driven. If a model remains blank, inspect description delivery, fixed frame, TF and display visibility; see [Qt/RViz troubleshooting](../../troubleshooting/rviz2-and-qt.md).

urdf_tutorial/display.launch.py is a course-described alternative, but urdf_tutorial is absent locally. No executable launch recipe for an uninspected package is claimed here.
