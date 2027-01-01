# ROS 2 Part 1 Complete Revision Guide

Robotics Learning Lab | Evidence reviewed 2027-01-01

## How to use this guide

Read the explanation, open the actual source, run a bounded experiment, then answer the self-check questions. This guide covers the whole personal roadmap; it does not claim all practicals are implemented. The course label is provisional and the ten practicals are not official chapter numbering.

Two original packages and nine source/configuration files were migrated byte-for-byte. Standard and custom C++ messaging and a new QoS reliability harness were verified. Parameters, launch/YAML, learner services/actions, executor comparisons and lifecycle nodes remain planned. The fundamentals GUI exercise remains unverified.

## Environment and evidence

Local: Ubuntu 26.04.1, source-built ROS 2 Jazzy, Python 3.14.4 tools venv, C++17 and rmw_fastrtps_cpp. In every terminal, from repository root, build with `bash scripts/build.sh`, then `source scripts/setup-environment.sh`. The script sources the tools venv, native base and repository overlay, in order. The original workspace stays intact.

The build completed for both packages with non-fatal CMake compatibility warnings. `colcon test` discovered zero tests. The follow-on `python scripts/smoke-test.py` verified standard/custom receipt and QoS compatibility. No package unit-test coverage is claimed. See [full verification](../VERIFICATION.md) and [source inventory](../README.md).

PDF hyperlinks target the intended GitHub main paths. New files will become available there only after owner-approved publication. The editable Markdown uses local relative links and remains the source of truth.

## Core communication choices

Use topics for ongoing streams, services for short request/response work, and actions for goal-oriented work with progress and cancellation handling. None of these patterns alone is a physical safety guarantee. Typed interfaces define data; server or node code supplies behavior.

## Contents

- [01-ros2-fundamentals](../lessons/01-ros2-fundamentals/README.md)
- [02-nodes-and-topics](../lessons/02-nodes-and-topics/README.md)
- [03-cpp-pub-sub](../lessons/03-cpp-pub-sub/README.md)
- [04-custom-messages](../lessons/04-custom-messages/README.md)
- [05-qos](../lessons/05-qos/README.md)
- [06-parameters](../lessons/06-parameters/README.md)
- [07-launch-and-yaml](../lessons/07-launch-and-yaml/README.md)
- [08-services](../lessons/08-services/README.md)
- [09-actions](../lessons/09-actions/README.md)
- [10-executors-lifecycle](../lessons/10-executors-lifecycle/README.md)


# ROS 2 fundamentals

## Completion status

**Implemented but unverified**. The workspace and C++ nodes exist and build. The complete fundamentals/GUI exercise is unverified.

Scope and actual tests: [verification report](../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Identify a package, workspace and overlay.
- Explain a distributed ROS graph.
- Inspect a running node and practice turtlesim separately.

## Explanation and robot analogy

ROS 2 is a set of libraries and tools for cooperating robot programs. A workspace groups packages; building creates an install space that can overlay a base installation. Unlike ROS 1, ROS 2 does not require a central ROS master for the usual DDS discovery path. A real robot resembles a team: sensing, planning and motor control each have a focused job.

## Terminology

Node: one participant in the graph. Package: unit of source/build metadata. Underlay: previously installed dependencies. Overlay: a workspace sourced above them.

## Code and evidence links

- [package metadata](../ros2_ws/src/master_ros2_pkg/package.xml)
- [build definition](../ros2_ws/src/master_ros2_pkg/CMakeLists.txt)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
ros2 pkg executables master_ros2_pkg
# Start publisher_node in another sourced terminal first.
ros2 node list
ros2 node info /publisher_node
# Optional GUI exercise; needs a desktop/display and turtlesim installed.
ros2 run turtlesim turtlesim_node
# In a second sourced terminal:
ros2 run turtlesim turtle_teleop_key
```

## Expected or observed results

Example, not captured: node list contains /publisher_node while it is running. The turtlesim window should show a turtle controlled by arrow keys when the teleop terminal has focus. Turtlesim is installed locally, but the GUI exercise was not run.

## Common errors and fixes

Package not found: source the base and repository overlay. GUI cannot open: use a desktop terminal with a working display; this is independent of whether C++ nodes build. No graph peers: check matching domain IDs and middleware setup.

## Small exercise

Draw a square with turtlesim, record the commands and explain which node publishes velocity commands.

## Self-check questions and answers

1. **Does ROS 2 require roscore?**

   No; the usual ROS 2 DDS discovery model does not use ROS 1 roscore.

2. **What does sourcing an overlay do?**

   It makes that workspace's installed packages discoverable above the underlay.

3. **Is an installed turtlesim package proof of a completed exercise?**

   No. The GUI and commands must actually be exercised and recorded.

## References

See [official sources](../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.


# Nodes and topics

## Completion status

**Verified**. Standard publisher/subscriber receipt verified on 2027-01-01; CLI exploration exercise remains for the learner.

Scope and actual tests: [verification report](../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Separate node, topic and message type.
- Inspect topic endpoints.
- Explain asynchronous streaming.

## Explanation and robot analogy

A publisher sends typed messages on a topic; any compatible subscriber can receive them without the publisher naming a receiver. A robot laser scanner can stream scans to both obstacle avoidance and logging. The topic is the shared channel, not a direct function call.

## Terminology

Publisher: sending endpoint. Subscriber: receiving endpoint. Topic: named typed stream. Message: one data sample. Discovery: how endpoints learn about one another.

## Code and evidence links

- [publisher](../ros2_ws/src/master_ros2_pkg/src/publisher_node.cpp)
- [subscriber](../ros2_ws/src/master_ros2_pkg/src/subscriber_node.cpp)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Run publisher_node and subscriber_node in separate sourced terminals.
ros2 topic list -t
ros2 topic info /std_string_topic --verbose
ros2 interface show std_msgs/msg/String
ros2 topic echo /std_string_topic std_msgs/msg/String --once
```

## Expected or observed results

Observed by the smoke harness: Received: Hello from my C++ ROS 2 publisher! The topic inspection commands above are revision commands, not captured output. Example: topic info should report a publisher and subscriber while both run.

## Common errors and fixes

Same topic name but different message types: align both endpoints. No samples: confirm the publisher is spinning, uses the same ROS_DOMAIN_ID and offers compatible QoS. CLI may add its own endpoint, changing counts.

## Small exercise

Run two subscriber processes and check that both receive the same stream. Record the endpoint counts.

## Self-check questions and answers

1. **Does one subscriber consume a message so others cannot see it?**

   No; compatible topic subscribers each receive the stream.

2. **Why inspect the message type?**

   Both endpoints need the same interface contract.

3. **Does a topic guarantee delivery to every late joiner?**

   No; durability, history and other QoS policies determine that behavior.

## References

See [official sources](../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.


# C++ publishers, subscribers and timers

## Completion status

**Verified**. Both original C++ executables built and their communication was verified. No production timing claim is made.

Scope and actual tests: [verification report](../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Trace construction, spinning and shutdown.
- Explain a timer callback.
- Understand shared ownership of ROS entities.

## Explanation and robot analogy

Both classes inherit from rclcpp::Node. The publisher keeps its publisher and wall timer as members so they remain alive. Every one second the timer prepares a String and publishes it. rclcpp::spin dispatches callbacks until shutdown. Think of a robot heartbeat: a periodic task reports health while other nodes react when a message arrives.

## Terminology

rclcpp: ROS 2 C++ client library. Callback: function run for an event. Wall timer: periodic callback based on wall/steady timing. SharedPtr: shared ownership that retains an entity.

## Code and evidence links

- [timer-driven publisher](../ros2_ws/src/master_ros2_pkg/src/publisher_node.cpp)
- [callback subscriber](../ros2_ws/src/master_ros2_pkg/src/subscriber_node.cpp)
- [executable targets](../ros2_ws/src/master_ros2_pkg/CMakeLists.txt)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Build first, then source the repository overlay again.
# Terminal 1
ros2 run master_ros2_pkg publisher_node
# Terminal 2, independently sourced
ros2 run master_ros2_pkg subscriber_node
# Automated bounded check from repository root:
python scripts/smoke-test.py
```

## Expected or observed results

Observed receipt: Received: Hello from my C++ ROS 2 publisher! The source uses a 1s wall timer. The test checks receipt, not precise real-time timing or a guaranteed frequency.

## Common errors and fixes

Undefined references at link time: inspect ament_target_dependencies. Executable absent: inspect install(TARGETS ... DESTINATION lib/${PROJECT_NAME}) and rebuild. Callback never runs: keep entities alive and spin the node.

## Small exercise

In a new follow-on change, add an incrementing sequence value to the standard string and measure approximate topic frequency. Preserve the original migration manifest.

## Self-check questions and answers

1. **Why retain timer_ as a member?**

   Destroying it would stop the timer callback.

2. **What does spin do?**

   It lets an executor wait for and dispatch callbacks.

3. **Does a 1s timer guarantee a hard real-time deadline?**

   No; scheduling, callback duration and system load affect actual execution.

## References

See [official sources](../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.


# Custom message interfaces

## Completion status

**Verified**. Schema generation, C++ compilation and Hello Robot / 42 communication verified on 2027-01-01.

Scope and actual tests: [verification report](../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Explain interface generation.
- Use an interface package from a C++ package.
- Check the exact schema and payload.

## Explanation and robot analogy

The interface package owns CustomMsg.msg, while the node package consumes the generated C++ type. This keeps the data contract reusable without coupling it to one node implementation. A robot might share a status label and an integer code; these fields provide structure instead of embedding everything in one string. The current values are a learning payload, not an established robot protocol.

## Terminology

rosidl: ROS interface generation tooling. Schema: field names and types. Generated header: compiler output from the interface. Interface package: package holding reusable message/service/action definitions.

## Code and evidence links

- [CustomMsg schema](../ros2_ws/src/master_ros2_interface/msg/CustomMsg.msg)
- [interface CMake](../ros2_ws/src/master_ros2_interface/CMakeLists.txt)
- [custom publisher](../ros2_ws/src/master_ros2_pkg/src/custom_publisher.cpp)
- [custom subscriber](../ros2_ws/src/master_ros2_pkg/src/custom_subscriber.cpp)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
ros2 interface show master_ros2_interface/msg/CustomMsg
# Terminal 1
ros2 run master_ros2_pkg custom_publisher
# Terminal 2
ros2 run master_ros2_pkg custom_subscriber
# Optional inspection while publisher runs:
ros2 topic echo /custom_topic master_ros2_interface/msg/CustomMsg --once
```

## Expected or observed results

The schema is string data followed by int32 number. Observed subscriber content: Received: Hello Robot, 42. CLI YAML formatting is an example only; its fields should be data: Hello Robot and number: 42.

## Common errors and fixes

Header not found: build the interface first with --packages-up-to master_ros2_pkg. Old schema after editing: rebuild all consumers and re-source the overlay. Invalid message type: check interface package name, generation and environment.

## Small exercise

As an explicitly new extension, add a timestamp with builtin_interfaces/Time, declare its dependency, rebuild both packages and explain why old consumers must be rebuilt.

## Self-check questions and answers

1. **Why a separate package?**

   Other nodes can depend on the data contract without depending on the example executables.

2. **What is the generated include name?**

   master_ros2_interface/msg/custom_msg.hpp.

3. **What are the original fields?**

   string data and int32 number.

## References

See [official sources](../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.


# Quality of Service

## Completion status

**Verified**. Reliability experiment verified by the new harness on 2027-01-01. History/durability behavior is explained but its experiments are planned.

Scope and actual tests: [verification report](../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Distinguish offered and requested QoS.
- Predict reliability compatibility.
- Explain history/depth and durability.

## Explanation and robot analogy

QoS describes communication expectations. A publisher offers a policy and a subscriber requests one. A best-effort source cannot satisfy a reliable request; a reliable source can satisfy a best-effort request. A robot camera may favor fresh frames over retransmission, whereas a low-rate status channel may favor reliable delivery. Reliability alone does not ensure a functioning safety system.

## Terminology

RELIABLE: delivery with retransmission under middleware constraints. BEST_EFFORT: send without that delivery guarantee. KEEP_LAST depth: retain a bounded recent history. VOLATILE: do not retain samples for late joiners. TRANSIENT_LOCAL: retain history at a live publisher for compatible late subscribers.

## Code and evidence links

- [explicit reliable/volatile publisher](../ros2_ws/src/master_ros2_pkg/src/custom_publisher.cpp)
- [default reliable subscriber](../ros2_ws/src/master_ros2_pkg/src/custom_subscriber.cpp)

The test code is a [new follow-on harness](../../../scripts/smoke-test.py), not original coursework.

| Publisher offer | Subscriber request | Reliability compatibility |
| --- | --- | --- |
| RELIABLE | RELIABLE | Yes |
| RELIABLE | BEST_EFFORT | Yes |
| BEST_EFFORT | BEST_EFFORT | Yes |
| BEST_EFFORT | RELIABLE | No |

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# New follow-on harness; from the repository root:
python scripts/smoke-test.py
# With custom nodes running, inspect configured endpoints:
ros2 topic info /custom_topic --verbose
# Example CLI best-effort probe against reliable custom_subscriber:
ros2 topic pub /custom_topic master_ros2_interface/msg/CustomMsg \
  "{data: qos_probe, number: 7}" --rate 5 --qos-reliability best_effort
```

## Expected or observed results

Observed: RELIABLE offer -> BEST_EFFORT request received Hello Robot, 42. BEST_EFFORT offer -> RELIABLE request produced an incompatible-QoS RELIABILITY warning and no Received line during a six-second window. Switching the test publisher to RELIABLE produced Received: QoS probe, 7. These are bounded local observations, not packet-loss benchmarks.

## Common errors and fixes

Graph discovery with no data: inspect QoS compatibility; discovery does not imply matching data endpoints. Unexpected old samples: examine durability and publisher lifetime. Depth is a queue/history limit, not a publish rate.

## Small exercise

Predict all four reliability pairings, then repeat with one topic at a time. Extend the harness to test TRANSIENT_LOCAL late joining, labeled as new work.

## Self-check questions and answers

1. **Is RELIABLE publisher -> BEST_EFFORT subscriber compatible?**

   Yes for reliability, provided other policies also match.

2. **Is BEST_EFFORT publisher -> RELIABLE subscriber compatible?**

   No; the offer cannot meet the request.

3. **Does depth 10 mean 10 Hz?**

   No; depth bounds retained samples, while timers and workload determine rate.

4. **Was durability late-joining tested?**

   No. Only reliability compatibility was exercised here.

## References

See [official sources](../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.


# Parameters

## Completion status

**Planned**. No robot_speed declaration, parameter callback or runtime experiment was found in the original source.

Scope and actual tests: [verification report](../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Declare and read robot_speed.
- Set a parameter at runtime.
- Apply validation and handle updates.

## Explanation and robot analogy

Parameters are named configuration values owned by a node. Declaring robot_speed sets its type/default and makes its intent explicit. A delivery robot might use a speed limit parameter, but changing the configuration is not the same as sending motor commands. Reading a parameter once during startup does not automatically update a cached variable later.

## Terminology

Declaration: register a typed parameter. Retrieval: read its value. Runtime update: request a new value. Validation callback: accept or reject a change. Descriptor: metadata such as description and ranges.

## Code and evidence links

- [existing node to extend](../ros2_ws/src/master_ros2_pkg/src/custom_publisher.cpp)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Planned exercise: first add declaration of robot_speed to a new follow-on node.
# Run that node, then inspect and update its parameter:
ros2 param list /custom_publisher
ros2 param get /custom_publisher robot_speed
ros2 param set /custom_publisher robot_speed 0.5
ros2 param dump /custom_publisher
```

## Expected or observed results

Example only: after implementing a double robot_speed parameter, get might return Double value is: 0.5. In the original source robot_speed is not declared, so get/set will fail for that name; the exercise is not yet implemented.

## Common errors and fixes

Parameter not declared: add declare_parameter<double>("robot_speed", 0.2). Changed value but unchanged behavior: update the cached state through a validated callback or read when needed. Wrong type: use a value matching the declared type.

## Small exercise

Add robot_speed as a new extension, reject negative values, log accepted updates, and verify a rejected value leaves the previous setting intact.

## Self-check questions and answers

1. **Can one node own another node's parameter directly?**

   Parameters belong to a node; other nodes use its parameter services.

2. **Does setting a parameter update a startup-only local copy?**

   No; code must respond to updates or retrieve the value again.

3. **Why validate speed?**

   Invalid configuration must be rejected before application logic uses it.

## References

See [official sources](../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.


# Launch files and YAML configuration

## Completion status

**Planned**. Launch/config files were absent. The original CMake is valid for its current executables; missing future install rules are not a current build defect.

Scope and actual tests: [verification report](../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Describe multi-node launch.
- Match YAML node keys to actual node names.
- Install launch and config assets.

## Explanation and robot analogy

A launch description starts and configures processes together; YAML stores readable parameter values. For a robot, one launch entry can start a sensor, a controller and diagnostics consistently. A YAML file does not create a parameter by itself: the target node still needs suitable parameter declarations.

## Terminology

Launch description: process/configuration plan. Node action: launch entry for a ROS node. ros__parameters: YAML map of parameters. Package share directory: installed location for non-executable assets.

## Code and evidence links

- [CMake file requiring future asset install rules](../ros2_ws/src/master_ros2_pkg/CMakeLists.txt)
- [current node name](../ros2_ws/src/master_ros2_pkg/src/custom_publisher.cpp)

Example YAML for future work (not an existing configuration file):

```yaml
custom_publisher:
  ros__parameters:
    robot_speed: 0.5
```

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Planned, not runnable until files and parameter support are added:
# ros2 launch master_ros2_pkg demo.launch.py
# ros2 run master_ros2_pkg custom_publisher --ros-args --params-file robot_params.yaml
# Current valid inspection:
ros2 pkg prefix master_ros2_pkg
```

## Expected or observed results

Example only: a future launch should start both custom nodes and load robot_speed. No launch/ or config/ directories exist in the copied packages, and no such behavior was tested.

## Common errors and fixes

Launch file not found: add install(DIRECTORY launch config DESTINATION share/${PROJECT_NAME}) only after those directories exist, and rebuild. YAML ignored: match the node name or a deliberate wildcard. Missing parameter: complete lesson 6 first.

## Small exercise

Create robot_params.yaml and a two-node Python launch file as a new extension. Declare launch/launch_ros runtime dependencies, install the files, and verify ros2 param get after launch.

## Self-check questions and answers

1. **Why install YAML?**

   An installed package should find configuration without relying on the source checkout.

2. **What YAML key contains parameter values?**

   ros__parameters under the matching node key.

3. **Does launch replace compilation?**

   No; C++ targets and interfaces still need to be built.

## References

See [official sources](../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.


# Services and request/response

## Completion status

**Planned**. No service implementation in the migrated source. Any external demo check is environment evidence only.

Scope and actual tests: [verification report](../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Distinguish a service from a topic.
- Read AddTwoInts request/response fields.
- Call a service with the CLI.

## Explanation and robot analogy

A service pairs one request with one response. It suits quick operations such as asking a robot to reset an internal counter. Long-running work with progress and cancellation fits an action better. AddTwoInts is a teaching interface: request fields a and b are int64, and the response contains int64 sum.

## Terminology

Client: sends a request. Server: implements the operation. Request: input fields. Response: returned fields. Future: handle for a result that may arrive later.

## Code and evidence links

- [current target inventory, with no service executable](../ros2_ws/src/master_ros2_pkg/CMakeLists.txt)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Optional upstream demo, not learner-written coursework:
# Requires demo_nodes_cpp in the base installation.
ros2 run demo_nodes_cpp add_two_ints_server
# Second sourced terminal:
ros2 service list -t
ros2 interface show example_interfaces/srv/AddTwoInts
ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 2, b: 3}"
```

## Expected or observed results

Observed environment demo: the upstream demo_nodes_cpp server and CLI request with a: 2, b: 3 returned AddTwoInts_Response(sum=5). The copied learner packages contain no service server or C++ client. Upstream demo availability does not change this lesson's implementation status.

## Common errors and fixes

Waiting for service: start the server, align domain IDs and confirm the service name/type. YAML parsing error: quote the request map. Deadlock in a callback: avoid blocking on a response handled by the same unavailable executor/group.

## Small exercise

Implement a learner-written AddTwoInts server as new follow-on work, then test positive, negative and zero values through the CLI before adding a C++ client.

## Self-check questions and answers

1. **Why not use a service for a live camera stream?**

   A topic models a continuous stream without a separate request for every sample.

2. **Where does sum come from?**

   The server computes it; the interface only defines the contract.

3. **Was a C++ service client found?**

   No; neither a server nor a client exists in the learner source.

## References

See [official sources](../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.


# Actions, feedback and cancellation

## Completion status

**Planned**. Only interface availability was verified. Learner action server/client, feedback and cancellation remain planned.

Scope and actual tests: [verification report](../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Identify goal, feedback and result.
- Distinguish cancellation requests from confirmed cancellation.
- Inspect the installed Fibonacci interface.

## Explanation and robot analogy

Actions represent work that takes time and can report progress. A navigation client sends a destination, receives progress and later gets a result. It may request cancellation, but the server must accept and handle it. An action uses multiple communication endpoints; it is not just a single topic.

## Terminology

Goal: requested work. Feedback: intermediate progress. Result: final payload. Status: accepted, executing, succeeded, aborted or canceled state. Goal handle: object managing one goal's lifecycle.

## Code and evidence links

- [current package manifest, without rclcpp_action](../ros2_ws/src/master_ros2_pkg/package.xml)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Installed interface inspection (verified locally):
ros2 interface show example_interfaces/action/Fibonacci
# Once a future /fibonacci server is running:
ros2 action list -t
# Planned CLI invocation; no server exists in this learner package:
# ros2 action send_goal /fibonacci example_interfaces/action/Fibonacci "{order: 5}" --feedback
```

## Expected or observed results

The inspected local type contains int32 order in the goal, int32[] sequence in the result and int32[] sequence in feedback. A future server might report a growing sequence; exact length conventions must match its implementation. No action goal/feedback/result/cancellation smoke test ran: action_tutorials_cpp is not installed and no learner server exists.

## Common errors and fixes

Type not found on another installation: inspect ros2 interface list; some tutorial versions use action_tutorials_interfaces/action/Fibonacci instead. Waiting for server: verify /fibonacci exists. Cancel request not honored: implement the server cancellation path; a client request alone is insufficient.

## Small exercise

Build a Fibonacci action server as a new extension using the locally available interface, add rclcpp_action and example_interfaces dependencies, and test success, invalid goal rejection and cancellation. Add a C++ client only as clearly labeled new work.

## Self-check questions and answers

1. **How does feedback differ from the result?**

   Feedback is progress while work runs; the result is final.

2. **Does requesting cancellation guarantee it?**

   No; the server must accept and complete the cancellation transition.

3. **Which Fibonacci package was found locally?**

   example_interfaces/action/Fibonacci; always inspect another environment rather than assuming.

## References

See [official sources](../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.


# Executors, callback groups and lifecycle

## Completion status

**Planned**. Basic spin exists; executor comparisons, callback-group experiments and managed lifecycle implementation remain planned.

Scope and actual tests: [verification report](../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Explain how an executor schedules callbacks.
- Compare single- and multi-threaded execution.
- Outline managed lifecycle transitions.

## Explanation and robot analogy

The original rclcpp::spin examples use a single-threaded executor. A slow callback can delay other callbacks. A multi-threaded executor can run eligible callbacks concurrently, but mutually exclusive callback groups and shared-state safety still matter. A managed lifecycle node separates configuration, activation and cleanup. A robot camera can configure its driver before it starts streaming.

## Terminology

Executor: schedules ready callbacks. Callback group: concurrency rules for related callbacks. Mutually exclusive: one callback at a time in that group. Reentrant: overlapping callbacks permitted. Lifecycle: explicit state/transition model for managed nodes.

## Code and evidence links

- [current simple spin call](../ros2_ws/src/master_ros2_pkg/src/publisher_node.cpp)
- [current dependencies](../ros2_ws/src/master_ros2_pkg/package.xml)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# The original nodes are ordinary nodes, not lifecycle nodes.
# Commands below are for a future managed node after implementation:
ros2 lifecycle nodes
# ros2 lifecycle get /managed_robot
# ros2 lifecycle set /managed_robot configure
# ros2 lifecycle set /managed_robot activate
# ros2 lifecycle set /managed_robot deactivate
# ros2 lifecycle set /managed_robot cleanup
```

## Expected or observed results

Example only: a future managed node moves unconfigured -> inactive after configure, then inactive -> active after activate. No managed node or concurrency benchmark exists in the learner source. The lifecycle demo package was not installed locally.

## Common errors and fixes

Multi-threaded executor shows no speedup: default mutually exclusive grouping may serialize callbacks. Race conditions: protect shared state and design callback ownership. Transition rejected: check the current lifecycle state and transition callback result.

## Small exercise

Add two timers with one deliberately slow callback. Record single-threaded behavior, then introduce separate groups with a multi-threaded executor and measure delays. Separately add a lifecycle node with rclcpp_lifecycle, testing configure/activate/deactivate/cleanup.

## Self-check questions and answers

1. **Does MultiThreadedExecutor make every callback concurrent?**

   No; group rules and available work still constrain scheduling.

2. **Is every rclcpp::Node a managed lifecycle node?**

   No; lifecycle behavior uses a specialized node and explicit transitions.

3. **Why deactivate before cleanup?**

   The state machine separates stopping active behavior from releasing configured resources.

## References

See [official sources](../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.


# Troubleshooting sequence

1. Open a fresh shell and source the correct base and repository overlay.
2. Confirm `ros2 pkg prefix master_ros2_pkg` points into the repository install space.
3. Inspect the expected message schema and actual executable target names.
4. Run a publisher/subscriber pair before relying on CLI graph output.
5. Check domain ID, QoS and discovery/network conditions.
6. Inspect build stderr and test results separately; zero tests is not coverage.

# Further study

DDS/RMW comparisons, durability experiments and optional containers are documented in [additional topics](../README.md). URDF/TF2/RViz2, Gazebo, MoveIt 2, Nav2, mathematics and perception are future stages in the [roadmap](../../../LEARNING_ROADMAP.md).

# Sources and rights

These are original explanations based on the inspected code and [primary references](../../../resources/references.md). No paid course slides or handouts are included. The repository license remains undecided; see [license decision](../../../LICENSE-DECISION.md).
