# RViz2 and Qt troubleshooting

These historical fixes come from the supplied learner account and original revision guide. New checks are listed separately in [evidence](../evidence/README.md). No genuine screenshot was supplied for import, and none was fabricated.

| Symptom | Diagnosis / historical resolution |
| --- | --- |
| colcon or rosdep missing | Activate the tools venv in that shell |
| robot_state_publisher unavailable | Built the already downloaded source and dependencies, then sourced install space |
| Remote branch jazzy not found | Inspected branches/tags; used ros2 plus 2.4.0 for the existing checkout |
| PyQt5 absent in venv | Checked interpreter/import paths and enabled system packages in that specific venv |
| Old PySide/Shiboken dependency reports | Working PyQt5 route used for targeted build; no blanket apt installation |
| CMake/setuptools warnings | Inspected final package summaries instead of treating stderr as failure |
| RViz complains about map | Selected world as the actual fixed frame |
| Blank RobotModel before description is selected | Added RobotModel and selected /robot_description; Reliable/Transient Local was recommended |
| Sliders update but model does not | Check /joint_states names/values, Robot State Publisher, TF and display visibility |

The five packages are now discoverable and Qt imports, but imports do not prove a usable display, working graphics backend or final rendering. The [manual acceptance checklist](../practicals/03-rviz2-and-joint-state-publisher/README.md) remains pending. No offscreen GUI run is being used as a substitute for observing the robot.

The installed Robot State Publisher supports the historical file-argument invocation with a deprecation warning. For future launch automation, pass the actual URDF string through robot_description and test it. urdf_tutorial is absent; do not present its display.launch.py as an installed workflow.
