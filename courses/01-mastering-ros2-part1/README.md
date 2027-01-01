# Mastering ROS 2 for Robotics Programming - Part 1

**Provisional course label supplied by the learner.** Update this heading and the top-level navigation label after confirming the enrolled course's exact identity. Folder names remain stable to preserve links. The public Coursera page currently lists a likely related course as [ROS 2 Foundations: Architecture, Programming & Core Concepts](https://www.coursera.org/learn/packt-ros-2-foundations-architecture-programming-and-core-concepts-4ztwg), part of the Mastering ROS 2 specialization. That is a candidate match, not confirmation of enrollment.

The [ten practicals](syllabus.md) are this lab's study sequence, not official course chapter numbering. [Progress](progress.md) distinguishes actual implementation from planned work. [Revision](revision/README.md) contains original notes and four generated PDFs.

## Migrated source inventory

| Package | Files / targets | Behavior |
| --- | --- | --- |
| [master_ros2_interface](ros2_ws/src/master_ros2_interface) | package.xml, CMakeLists.txt, msg/CustomMsg.msg | Generates string data + int32 number |
| [master_ros2_pkg](ros2_ws/src/master_ros2_pkg) | package.xml, CMakeLists.txt, four C++ sources | Builds and installs four executables |

| Executable | Topic | Type | Implementation |
| --- | --- | --- | --- |
| publisher_node | std_string_topic | std_msgs/msg/String | 1s timer publishes fixed greeting |
| subscriber_node | std_string_topic | std_msgs/msg/String | Logs each received greeting |
| custom_publisher | custom_topic | master_ros2_interface/msg/CustomMsg | 1s timer; Hello Robot, 42; RELIABLE, KEEP_LAST(10), VOLATILE |
| custom_subscriber | custom_topic | master_ros2_interface/msg/CustomMsg | Logs received fields; depth-10 default reliable/volatile QoS |

Nine files were copied byte-for-byte from the original source packages. Their SHA-256 fingerprints are in [source-manifest.json](source-manifest.json). The original source was not edited. No source build/configuration corrections were necessary. CMake minimum 3.8 causes a non-fatal deprecation warning on the local newer toolchain; it is recorded rather than silently changing coursework.

No launch, YAML, parameter examples, service/action servers or clients, lifecycle code or executor comparison was found. The new [smoke harness](../../scripts/smoke-test.py), scripts, documentation and CI are follow-on additions, not original coursework.

## Build and verify

From the repository root:

```bash
bash scripts/build.sh
source scripts/setup-environment.sh
python scripts/smoke-test.py
cd courses/01-mastering-ros2-part1/ros2_ws
colcon test --packages-select master_ros2_interface master_ros2_pkg --return-code-on-test-failure
colcon test-result --verbose
```

Package tests currently discover zero tests. The separate smoke harness supplies actual runtime checks. See [VERIFICATION.md](VERIFICATION.md) for observations, limitations and the environment distinction between native and CI setups.

## Additional topics

- [DDS and RMW](additional-topics/dds-and-rmw/README.md)
- [ROS_DOMAIN_ID](additional-topics/ros-domain-id/README.md)
- [Optional Docker development](additional-topics/docker-development/README.md)
- [Assignments](assignments/README.md)
