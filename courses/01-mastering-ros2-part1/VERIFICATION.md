# Migration and verification report

Date: **2027-01-01** (Asia/Karachi). This report contains observed results and explicit limits, not reconstructed build logs or screenshots.

## Source inspection and preservation

The original workspace was inspected read-only. Its two source packages contain **nine files**: two package.xml manifests, two CMakeLists.txt files, one CustomMsg.msg and four C++ sources. Every file was read before migration. All nine were copied byte-for-byte into this repository. [source-manifest.json](source-manifest.json) records initial SHA-256 values; a final hash comparison checks both the original and repository copy against that snapshot.

The original workspace's latest build folder was dated 2026-12-27; its master_ros2_pkg stderr.log was empty. That historical log was not treated as proof of the repository build. Original build/install/log trees were not copied. No original files were modified or deleted.

## Package/configuration audit

| Check | Finding |
| --- | --- |
| Package names vs CMake project() | master_ros2_pkg and master_ros2_interface match |
| Node dependencies | rclcpp, std_msgs and master_ros2_interface declared and linked where used |
| Interface generation | Separate interface package; rosidl_default_generators, rosidl_default_runtime, interface group membership present |
| Schema | CustomMsg.msg: string data and int32 number |
| Executables | publisher_node, subscriber_node, custom_publisher, custom_subscriber all defined and installed |
| Install destination | lib/${PROJECT_NAME}; ROS CLI discovers all four |
| Launch/config assets | Absent in original; no invalid install rules for absent files were added |
| License metadata | Original TODO declarations retained; owner decision pending |
| Source repairs | None necessary; no C++ or package build files changed |

No robot_speed parameter, launch/YAML files, service/action implementation, explicit callback groups, executor comparison or managed lifecycle node was found. A plain rclcpp::spin call is not evidence of those later practicals.

## Actual local environment

- Ubuntu 26.04.1 LTS.
- Source-built ROS 2 Jazzy base; no native /opt/ros/jazzy assumption.
- Tools venv reports Python 3.14.4.
- Active backend: rmw_fastrtps_cpp (Fast DDS).
- C++17 in the learner node package.
- Original environment inspection sourced tools venv, native base, then original overlay.
- Repository validation used tools venv, native base, then repository local overlay, keeping the original overlay out of the validation shell.

Local paths in instructions are examples using ~ or environment variables; generated logs containing absolute machine paths remain ignored.

## Build outcome

From the repository's final ros2_ws directory, against the already installed native base:

```bash
colcon build --symlink-install --packages-up-to master_ros2_pkg
```

Observed result: **2 packages finished [36.0s]**. master_ros2_interface took 17.5s and master_ros2_pkg took 18.3s in that clean final-location build. Both emitted a CMake deprecation warning that compatibility with CMake < 3.10 will be removed in a future version; their original minimum is 3.8. These warnings did not prevent compilation or linking. No dependency was missing for these two packages.

An incremental run through the new build.sh script was also checked. ros2 pkg prefix resolved master_ros2_pkg into the repository copy, ros2 pkg executables listed all four expected targets, and ros2 interface show printed the two CustomMsg fields.

## Tests actually run

### Repository messaging and QoS

The [follow-on smoke harness](../../scripts/smoke-test.py) is new verification tooling, not original coursework. It checks that the installed package prefix is in this repository, starts bounded test processes and stops them afterward. Domain 87 was used.

| Check | Observed result |
| --- | --- |
| Standard C++ publisher -> subscriber | PASS: Received: Hello from my C++ ROS 2 publisher! |
| Custom C++ publisher -> subscriber | PASS: Received: Hello Robot, 42 |
| RELIABLE custom publisher -> BEST_EFFORT probe subscription | PASS: Hello Robot, 42 received |
| BEST_EFFORT probe publisher -> RELIABLE custom subscriber | PASS: incompatible QoS / RELIABILITY warning; no Received line in six-second observation |
| RELIABLE probe publisher -> same custom subscriber | PASS positive control: Received: QoS probe, 7 |

The first sandbox run passed via available local communication but emitted blocked UDP/getifaddrs errors. The harness was rerun with approved local network access; **all five checks passed without those transport errors**. The expected incompatible-QoS warning remained part of the negative test. This is a local compatibility test, not a packet-loss, performance, security or hard-real-time benchmark. History and durability late-join experiments were not run.

### Package test discovery

```bash
colcon test --packages-select master_ros2_interface master_ros2_pkg --return-code-on-test-failure
colcon test-result --verbose
```

Actual result: **0 tests, 0 errors, 0 failures, 0 skipped**. The source does not register unit tests. An empty passing test run is not package test coverage; runtime evidence comes from the separate harness above.

### Service/action environment checks

The installed upstream demo_nodes_cpp add_two_ints_server was run on domain 88. A CLI request to /add_two_ints using example_interfaces/srv/AddTwoInts with `{a: 2, b: 3}` returned `AddTwoInts_Response(sum=5)`. The temporary server was stopped. This proves the installed environment demo, not a learner-written service.

ros2 interface show confirmed **example_interfaces/action/Fibonacci** with int32 order goal and int32[] sequence in result and feedback. Both action_tutorials_cpp and lifecycle demo package lookups reported **Package not found**. No action execution/cancellation or lifecycle smoke test ran. No learner implementations exist for those tests. turtlesim executables were present, but the GUI practical was not run.

## Documentation and tooling validation

Bash scripts were syntax-checked, Python scripts parsed, and source sync's default dry run proposed no changes against the migrated source. All 220 relative Markdown file links resolved, and all ten lessons passed section/self-check completeness checks. The CI YAML, triggers, runner and working-directory paths were checked locally. Each planned example is labeled; no fictional terminal logs, screenshots, certificates or CI badges were added.

Four original PDFs were generated from editable Markdown with ReportLab and embedded DejaVu fonts: complete guide 18 pages, commands 2, questions 3 and index 2. All 25 pages were rendered and visually inspected; page numbering, code blocks, tables and links were checked. A repeated build produced identical SHA-256 values for all four PDFs. The document build is separate from the ROS Python environment. No external course PDFs were copied. A targeted filename search found an unrelated URDF/RRBot revision guide, not a matching Part 1 guide; it was left untouched.

PDFs are marked binary in .gitattributes so Git does not interpret their internal streams as source text. New authored text passes the Git whitespace check. The original publisher_node.cpp includes extra blank lines at EOF; these were intentionally preserved to keep its migration byte-for-byte identical.

.gitignore was checked against generated build/install/log paths, venv/cache files and sample credential names. Tracked/staged content was scanned for credentials and unintended local paths. Source package maintainer metadata remains as originally supplied; no credential files were imported.

## CI and publication limits

The prepared workflow uses Ubuntu 24.04 and packaged Jazzy as a separate environment. It installs declared dependencies, builds the packages, reports package test results and runs the smoke harness. **It has not run on GitHub**, and no identical-environment claim is made.

This migration stops at a local commit. The earlier public remote scaffold already exists; no migration push, visibility change, description change or default-branch setting change was made. See [publication notes](../../PUBLISHING.md). License and course-title confirmation remain owner decisions.
