# ROS 2 Part 1 Practical Index

This is a personal study index, not the official course module order. Status is based on inspected source and the 2027-01-01 verification run. Read each lesson's scope before treating a partial concept as complete.

| Practical | Topic | Status |
| --- | --- | --- |
| [01-ros2-fundamentals](../lessons/01-ros2-fundamentals/README.md) | ROS 2 fundamentals | Implemented but unverified |
| [02-nodes-and-topics](../lessons/02-nodes-and-topics/README.md) | Nodes and topics | Verified |
| [03-cpp-pub-sub](../lessons/03-cpp-pub-sub/README.md) | C++ publishers, subscribers and timers | Verified |
| [04-custom-messages](../lessons/04-custom-messages/README.md) | Custom message interfaces | Verified |
| [05-qos](../lessons/05-qos/README.md) | Quality of Service | Verified |
| [06-parameters](../lessons/06-parameters/README.md) | Parameters | Planned |
| [07-launch-and-yaml](../lessons/07-launch-and-yaml/README.md) | Launch files and YAML configuration | Planned |
| [08-services](../lessons/08-services/README.md) | Services and request/response | Planned |
| [09-actions](../lessons/09-actions/README.md) | Actions, feedback and cancellation | Planned |
| [10-executors-lifecycle](../lessons/10-executors-lifecycle/README.md) | Executors, callback groups and lifecycle | Planned |

## Actual executable map

| Target | Source | Purpose |
| --- | --- | --- |
| publisher_node | [publisher_node.cpp](../ros2_ws/src/master_ros2_pkg/src/publisher_node.cpp) | Standard String publisher |
| subscriber_node | [subscriber_node.cpp](../ros2_ws/src/master_ros2_pkg/src/subscriber_node.cpp) | Standard String subscriber |
| custom_publisher | [custom_publisher.cpp](../ros2_ws/src/master_ros2_pkg/src/custom_publisher.cpp) | CustomMsg publisher |
| custom_subscriber | [custom_subscriber.cpp](../ros2_ws/src/master_ros2_pkg/src/custom_subscriber.cpp) | CustomMsg subscriber |

## Interface and package map

[CustomMsg.msg](../ros2_ws/src/master_ros2_interface/msg/CustomMsg.msg) contains string data and int32 number. The [interface CMake](../ros2_ws/src/master_ros2_interface/CMakeLists.txt) generates the type. The [node CMake](../ros2_ws/src/master_ros2_pkg/CMakeLists.txt) links and installs all four targets. No launch/YAML assets or learner service/action/lifecycle targets were found.

## Verification entry points

From repository root, build and source first, then run the follow-on harness:

```bash
bash scripts/build.sh
source scripts/setup-environment.sh
python scripts/smoke-test.py
```

The [verification report](../VERIFICATION.md) records actual results. Tests only establish the scoped behaviors they check. History/durability, multi-threaded scheduling, GUI work and later roadmap projects remain untested.

## Navigation

[Course inventory](../README.md), [progress](../progress.md), [complete guide](complete-revision-guide.md), [commands](commands-cheatsheet.md), [questions](interview-questions.md), [additional topics](../README.md).
