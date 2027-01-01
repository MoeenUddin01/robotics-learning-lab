# ROS 2 Interview Questions

Original study questions, not a claim about an employer's interview process. Answer aloud, then check the explanation and run the relevant practical. A good answer separates conceptual understanding from behavior actually tested in this lab.

## 01-ros2-fundamentals

1. **Does ROS 2 require roscore?**

   No; the usual ROS 2 DDS discovery model does not use ROS 1 roscore.

2. **What does sourcing an overlay do?**

   It makes that workspace's installed packages discoverable above the underlay.

3. **Is an installed turtlesim package proof of a completed exercise?**

   No. The GUI and commands must actually be exercised and recorded.


## 02-nodes-and-topics

1. **Does one subscriber consume a message so others cannot see it?**

   No; compatible topic subscribers each receive the stream.

2. **Why inspect the message type?**

   Both endpoints need the same interface contract.

3. **Does a topic guarantee delivery to every late joiner?**

   No; durability, history and other QoS policies determine that behavior.


## 03-cpp-pub-sub

1. **Why retain timer_ as a member?**

   Destroying it would stop the timer callback.

2. **What does spin do?**

   It lets an executor wait for and dispatch callbacks.

3. **Does a 1s timer guarantee a hard real-time deadline?**

   No; scheduling, callback duration and system load affect actual execution.


## 04-custom-messages

1. **Why a separate package?**

   Other nodes can depend on the data contract without depending on the example executables.

2. **What is the generated include name?**

   master_ros2_interface/msg/custom_msg.hpp.

3. **What are the original fields?**

   string data and int32 number.


## 05-qos

1. **Is RELIABLE publisher -> BEST_EFFORT subscriber compatible?**

   Yes for reliability, provided other policies also match.

2. **Is BEST_EFFORT publisher -> RELIABLE subscriber compatible?**

   No; the offer cannot meet the request.

3. **Does depth 10 mean 10 Hz?**

   No; depth bounds retained samples, while timers and workload determine rate.

4. **Was durability late-joining tested?**

   No. Only reliability compatibility was exercised here.


## 06-parameters

1. **Can one node own another node's parameter directly?**

   Parameters belong to a node; other nodes use its parameter services.

2. **Does setting a parameter update a startup-only local copy?**

   No; code must respond to updates or retrieve the value again.

3. **Why validate speed?**

   Invalid configuration must be rejected before application logic uses it.


## 07-launch-and-yaml

1. **Why install YAML?**

   An installed package should find configuration without relying on the source checkout.

2. **What YAML key contains parameter values?**

   ros__parameters under the matching node key.

3. **Does launch replace compilation?**

   No; C++ targets and interfaces still need to be built.


## 08-services

1. **Why not use a service for a live camera stream?**

   A topic models a continuous stream without a separate request for every sample.

2. **Where does sum come from?**

   The server computes it; the interface only defines the contract.

3. **Was a C++ service client found?**

   No; neither a server nor a client exists in the learner source.


## 09-actions

1. **How does feedback differ from the result?**

   Feedback is progress while work runs; the result is final.

2. **Does requesting cancellation guarantee it?**

   No; the server must accept and complete the cancellation transition.

3. **Which Fibonacci package was found locally?**

   example_interfaces/action/Fibonacci; always inspect another environment rather than assuming.


## 10-executors-lifecycle

1. **Does MultiThreadedExecutor make every callback concurrent?**

   No; group rules and available work still constrain scheduling.

2. **Is every rclcpp::Node a managed lifecycle node?**

   No; lifecycle behavior uses a specialized node and explicit transitions.

3. **Why deactivate before cleanup?**

   The state machine separates stopping active behavior from releasing configured resources.


## Evidence and honesty

**How would you describe this repository in an interview?**

I migrated two packages unchanged, built four C++ executables and verified standard/custom messaging plus reliability QoS with a new harness. I have notes for later topics, but have not yet implemented learner services/actions or lifecycle nodes. Package unit tests currently number zero; the smoke test is separate.

**What is the difference between the local environment and CI?**

The local host uses Ubuntu 26.04 with source-built Jazzy and Python 3.14.4. The prepared CI targets Ubuntu 24.04 with packaged Jazzy and has not yet run. A passing local test would not establish an identical CI environment.

See [full guide](complete-revision-guide.md), [practical index](practical-index.md) and [verification](../VERIFICATION.md).
