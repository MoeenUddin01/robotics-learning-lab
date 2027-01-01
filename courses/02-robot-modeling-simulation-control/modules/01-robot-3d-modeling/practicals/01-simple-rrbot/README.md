# Practical 01 — Standalone RRBot

**Verified in repo** for source identity, parsing and scoped headless TF behavior on 2027-01-01. Final RViz rendering/movement is pending. [simple_rrbot.urdf](simple_rrbot.urdf) is the single canonical model; other lessons link here rather than duplicate it.

The original was copied from the example local path ~/robotics_ws/simple_rrbot.urdf and left unchanged. It matches the learner-supplied earlier model description; no differences were found. Hashes are recorded in [the manifest](../../evidence/source-manifest.json).

| Item | Actual value |
| --- | --- |
| Robot | rrbot |
| Links | world, single_rrbot_link1, single_rrbot_link2, single_rrbot_link3 |
| base_joint | Fixed, world -> link1, origin 0 0 0.1 m |
| joint1 | Revolute, link1 -> link2, origin 0 0 0.1 m, Y axis |
| joint2 | Revolute, link2 -> link3, origin 0 0 1.0 m, Y axis |
| Base visual | Box 0.3 0.3 0.2 m, centered at link1 |
| Arm visuals | Each box 0.1 0.1 1.0 m, visual center 0 0 0.5 m |
| Moving-joint limits | -3.14 to 3.14 rad, effort 10 Nm, velocity 2 rad/s |
| DOF | Two independently movable revolute joints |
| Physical integration | No collision/inertial, controllers, hardware or sensors |

```mermaid
flowchart TD
  W[world] -->|base_joint: fixed| B[single_rrbot_link1]
  B -->|joint1: revolute about Y| L2[single_rrbot_link2]
  L2 -->|joint2: revolute about Y| L3[single_rrbot_link3]
```


## Original illustrative diagram

![Zero-pose dimensions and frames](diagrams/rrbot-zero-pose.svg)

This is an original explanatory drawing, not a screenshot or evidence of a GUI run. At zero pose, world Z=0, base/link1 center Z=0.1, shoulder/link2 Z=0.2, elbow/link3 Z=1.2 and the visible distal tip Z=2.2 m. Both moving axes point along Y, perpendicular to this X/Z view. Joint2 is one metre from joint1 in the link2 frame because the preceding arm is one metre long. The visual origin at half-length centers each box along its span; it does not set the joint location.

## Generated tree diagram

![Tree generated from the copied URDF](diagrams/kinematic-tree.svg)

This graph is new follow-on work, generated on 2027-01-01. [Reproduction steps](diagrams/README.md) and [validator output](../../evidence/check-urdf.txt) are provided. It proves structural derivation from the URDF, not rendered motion or physical correctness.

From repository root, source the native base and tools venv, then follow [validation](../02-urdf-validation/README.md), [visualization](../03-rviz2-and-joint-state-publisher/README.md) and [TF inspection](../04-tf-and-topic-inspection/README.md).
