# Nodes and topics

## Completion status

**Verified**. Standard publisher/subscriber receipt verified on 2027-01-01; CLI exploration exercise remains for the learner.

Scope and actual tests: [verification report](../../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Separate node, topic and message type.
- Inspect topic endpoints.
- Explain asynchronous streaming.

## Explanation and robot analogy

A publisher sends typed messages on a topic; any compatible subscriber can receive them without the publisher naming a receiver. A robot laser scanner can stream scans to both obstacle avoidance and logging. The topic is the shared channel, not a direct function call.

## Terminology

Publisher: sending endpoint. Subscriber: receiving endpoint. Topic: named typed stream. Message: one data sample. Discovery: how endpoints learn about one another.

## Code and evidence links

- [publisher](../../ros2_ws/src/master_ros2_pkg/src/publisher_node.cpp)
- [subscriber](../../ros2_ws/src/master_ros2_pkg/src/subscriber_node.cpp)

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

See [official sources](../../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.
