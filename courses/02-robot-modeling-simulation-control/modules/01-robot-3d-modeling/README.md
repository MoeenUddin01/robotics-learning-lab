# Module 1: Working with Robot 3D Modeling in ROS 2

**In progress.** This module heading is supplied by the learner and confirmed on the public course page. The nine lesson headings below are this lab's revision structure, not official sublesson names. The current milestone is standalone RRBot creation/validation and understanding the ROS visualization pipeline. Full Part 2 completion is not claimed.

## Start here

- [Actual RRBot practical](practicals/01-simple-rrbot/README.md): unchanged canonical model and dimensioned diagrams.
- [Validation](practicals/02-urdf-validation/README.md): original/repository checks and new graph exercise.
- [Three-terminal visualization](practicals/03-rviz2-and-joint-state-publisher/README.md): final GUI checklist pending.
- [Topics and TF](practicals/04-tf-and-topic-inspection/README.md): new bounded headless checks and planned manual diagnostics.
- [Evidence register](evidence/README.md): supplied history, actual commands/results and limits.
- [Revision](revision/README.md): editable notes and the unchanged original 11-page PDF.

## Lessons

1. [Robot modeling fundamentals](lessons/01-robot-modeling-fundamentals/README.md) — Studied.
2. [CAD tools and export](lessons/02-cad-tools-and-export/README.md) — Studied.
3. [URDF and Xacro fundamentals](lessons/03-urdf-and-xacro-fundamentals/README.md) — Studied; URDF inspection Verified in repo; Xacro Planned.
4. [Links, geometry and physical properties](lessons/04-urdf-links-and-geometry/README.md) — Verified in repo for visual-only geometry; collision/inertia Planned.
5. [Joints, limits and kinematic trees](lessons/05-urdf-joints-and-dof/README.md) — Studied; RRBot revolute/fixed tree Verified in repo.
6. [RRBot model and validation](lessons/06-rrbot-model-and-validation/README.md) — Verified in repo.
7. [RViz2 visualization](lessons/07-rviz2-visualization/README.md) — Historically verified for tool startup; final rendering/motion Blocked by unavailable visual evidence.
8. [Robot State Publisher and TF data flow](lessons/08-robot-state-and-tf/README.md) — Verified in repo for headless data flow; GUI TF display Planned.
9. [Modeling best practices](lessons/09-modeling-best-practices/README.md) — Studied; production packaging and simulation Planned.

## What was actually migrated

One standalone URDF and one authorized original revision PDF were copied byte-for-byte. No Chapter04 folder, launch file, .xacro, saved .rviz config, mesh or description package was located in the inspected coursework roots. No publisher/course source was fetched. The two original assets and every Part 1 file remain intact.

The new graph SVG and headless verification harness are follow-on work. They are not attributed to the earlier course session. No base ROS rebuild, apt install, venv edit or GUI startup was performed during this integration. A CI-only check is prepared for the separate Ubuntu 24.04/Jazzy environment and has not been run remotely for this change.

## Visualization architecture

```mermaid
flowchart LR
  U[URDF file] --> R[Robot State Publisher]
  R -->|/robot_description| J[Joint State Publisher GUI]
  J -->|/joint_states| R
  R -->|/robot_description| V[RViz2]
  R -->|/tf and /tf_static| V
```


The GUI publishes positions, not torque or physical control. RViz consumes geometry plus transforms; it is not a physics simulator. New headless checks verify retained description, joint-state values and composed TF without proving visual rendering.

## Next work

Finish the RViz model/movement checklist first. Then add a saved RViz config and manual topic/TF inspection. Xacro, CAD export, existing robot models, description packaging/launch, collision/inertia, simulation and control remain Planned. Do not create future module scaffolding without real content.
