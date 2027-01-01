# Module 1 evidence register

Integration/inspection date: **2027-01-01**, Asia/Karachi. Module 1 remains **in progress**. No raw historical terminal log or screenshot was imported. Historical statements below come from the learner-supplied Module 1 request and authorized original revision guide; they are not independent new runtime observations.

## Categories

Studied = conceptual coverage. Historically verified = supplied historical result, not rerun at the earlier time. Verified in repo = actual copied model or scoped behavior checked now. Implemented, unverified = asset exists without corresponding runtime check. Planned = not implemented. Blocked = a stated dependency/evidence gap prevents a specific check.

## Evidence index

| ID | Date | Source | What it proves | Status |
| --- | --- | --- | --- | --- |
| H01 | Exact event date not supplied | Learner account and original guide | Historical model creation and successful validator transcript | Historically verified |
| H02 | Exact event date not supplied | Learner account | 159 packages / 23 min 10 s / 112 stderr summaries, no failures reported | Historically verified; not rebuilt |
| H03 | Exact event date not supplied | Learner account and original guide | ros2 branch/tag 2.4.0, Qt workaround and targeted three-package build in 16.8 s | Historically verified; no environment edit now |
| H04 | Exact event date not supplied | Learner account and original guide | GUI detected both joints; RViz opened, world selected and RobotModel/topic configured | Historically verified; final model/motion unconfirmed |
| R01 | 2027-01-01 | [Migration hashes](source-manifest.json) | Original/copied URDF and 11-page PDF byte identity | Verified in repo |
| R02 | 2027-01-01 | [Validator output](check-urdf.txt) | Repository URDF parses with expected world-root tree; original also checked | Verified in repo |
| R03 | 2027-01-01 | Current package/interpreter inspection | Python 3.14.4, Qt 5.15.18, five packages, graph tools; tag 2.4.0 | Verified in repo verification environment |
| R04 | 2027-01-01 | [Generated graph](../practicals/01-simple-rrbot/diagrams/README.md) | New structural graph from actual canonical URDF | Verified in repo; new follow-on exercise |
| R05 | 2027-01-01 | [Headless output](headless-smoke-test.txt) and [harness](../../../../../scripts/smoke-test-rrbot.py) | Retained description, joint states and composed TF at two configurations | Verified in repo; new follow-on exercise |
| P01 | Pending | No confirmed final visual capture | Final full robot rendering and response to both sliders | Blocked by unavailable visual evidence |
| P02 | Pending | No implementation | Xacro, description package, launch/RViz config, CAD export, collision/inertia, simulation/control | Planned |
| P03 | Pending | Not run manually | CLI topic/tf2_echo, RViz TF display, changed axis/limits/length exercises | Planned; automated API tests are separate |

## Current environment checks actually run

After sourcing the tools venv and native base: python --version and system Python both report 3.14.4; command lookup finds colcon, rosdep, check_urdf, urdf_to_graphiz and dot. Exact package lookup finds rviz2, robot_state_publisher, joint_state_publisher, joint_state_publisher_gui and python_qt_binding (also urdf/parser packages). A PyQt5 QtCore import reports 5.15.18. pyvenv.cfg was read, not modified; system package access is already enabled. The existing joint publisher checkout describes exact tag 2.4.0. xacro and urdf_tutorial did not appear in the package list.

The targeted coursework search found only the standalone URDF; no launch, Xacro, RViz config or mesh package was found there. No Chapter04 folder was located in the inspected coursework/robotics-download roots. This is a scoped search, not a claim about every file on the machine. No screenshot was copied. Neither the native ROS source tree nor Part 1 was migrated again.

## Actual model/runtime checks

check_urdf was run on the original read-only and on the repository copy; the saved output is the genuine repository result. Inspection confirms the supplied link/joint/size/origin/axis/limit description matches the file. Both model files and both PDF files have matching SHA-256 values.

The graph command ran in a temporary directory and created .gv and a temporary graph PDF, with deprecation warnings for the graphiz spelling and implicit output. Graphviz converted .gv to the committed SVG. This is new work, not a preexisting course graph. The original dimensioned SVG is an illustration, not a runtime capture.

The headless harness uses domain 96 by default, starts only installed robot_state_publisher plus non-GUI joint_state_publisher and a verification subscriber, and cleans up its processes. It subscribes after startup and confirms received description text matches the model. It checks expected joint names/positions, static base Z=0.1 and composed link3 translation/rotation at q=(0,0) and (0.5,-0.25). The latter translation is approximately (0.479426,0,1.077583) m; orientation is Y rotation q1+q2. These are link3-origin values, not a tool-tip frame.

The sandbox run passed through available local communication but emitted blocked UDP/getifaddrs errors. A rerun with approved local network access passed and produced [the recorded output](headless-smoke-test.txt) without those transport errors. Node stdout/stderr was kept in temporary streams because native paths and timestamps are not needed for the public evidence summary. The installed file-argument compatibility fallback was inspected in source and exercised; it is deprecated in favor of supplying robot_description as a parameter.

No GUI, CLI tf2_echo, manual topic echo, TF display, Xacro conversion, simulator or hardware check ran. Headless API checks cannot prove final RViz appearance, slider behavior, physical dynamics or safety.

## Repository checks and CI boundary

The integration checks relative links, required lesson sections and answered self-checks, XML/SVG parsing, PDF readability, hashes and Part 1 preservation. The copied PDF is the existing original, not a generated replacement. No new publisher/course source, screenshots, credentials or system logs were imported. Generated ROS logs stay outside Git.

CI is extended narrowly with liburdfdom-tools installation and check_urdf against the standalone model in the existing separate Ubuntu 24.04/Jazzy job. Existing Part 1 steps are preserved. This CI extension has not run remotely; native Ubuntu 26.04 results do not imply identical packaged Jazzy behavior. No new ROS package or colcon build was invented for the standalone file. No remote changes or push occur in this integration.

## Final local integration checks

- All 384 relative Markdown file/image links resolve across the repository.
- All nine lessons include the required sections and 3-5 answered self-check questions.
- The original URDF and original PDF still match their repository copies and the saved manifest.
- 39 tracked Part 1 files match the pre-integration SHA-256 snapshot; no Part 1 path is changed.
- Existing Part 1 CI steps are byte-for-byte preserved; CI YAML/triggers and all run-block Bash syntax pass local checks. The new step has not run remotely.
- Both SVGs parse and were rendered/visually reviewed. The copied original PDF has 11 readable pages, all rendered and visually reviewed; it was not regenerated.
- New Python code parses. The headless test passed with approved local network access and stopped its publishers; its stdout evidence is saved without private machine paths.
- Representative generated/cache/credential paths remain ignored; new content was reviewed for secrets, absolute personal paths and unintended generated files.

The local commit is the review boundary. No push, remote/visibility/history change or license decision is part of this integration.
