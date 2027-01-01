# Module 1 practical index

| Practical | Canonical asset / execution | Current evidence | Next step |
| --- | --- | --- | --- |
| [01 RRBot](../practicals/01-simple-rrbot/README.md) | [simple_rrbot.urdf](../practicals/01-simple-rrbot/simple_rrbot.urdf) | Matches original model and copy hash | Keep one authoritative source |
| [02 Validation](../practicals/02-urdf-validation/README.md) | check_urdf; optional graph tools | Original/copy parse; new derived graph | Explain limits of parser validation |
| [03 Visualization](../practicals/03-rviz2-and-joint-state-publisher/README.md) | Three terminals: RSP, JSP GUI, RViz2 | Historical startup only | Confirm final render and slider response |
| [04 Topics/TF](../practicals/04-tf-and-topic-inspection/README.md) | scripts/smoke-test-rrbot.py from repository root | New headless checks at two configurations | Manual topic/tf2_echo and TF display |

Expected tree: world -> fixed base_joint -> link1 -> revolute joint1 -> link2 -> revolute joint2 -> link3. Expected zero-pose link3 origin Z=1.2 m; the visible tip is Z=2.2 m, not a named frame. The nonzero tested pose is recorded in [evidence](../evidence/README.md).

[Setup and runnable commands](commands-cheatsheet.md), [complete notes](complete-notes.md), [quick reference](quick-reference.md), [questions](self-check-questions.md), [original PDF](pdfs/ROS2_URDF_RRBot_Practical_Revision_Guide.pdf).

Next implementations are new follow-on work: saved RViz config, Xacro conversion, a description package and launch, collision/inertia and later simulation/control. None is falsely attributed to the original practical.
