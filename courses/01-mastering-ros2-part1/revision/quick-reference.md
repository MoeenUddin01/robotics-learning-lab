# ROS 2 quick reference

## Verified source facts

- Standard topic: std_string_topic, type std_msgs/msg/String, one-second timer.
- Custom topic: custom_topic, type master_ros2_interface/msg/CustomMsg.
- Custom fields: string data and int32 number; transmitted values Hello Robot and 42.
- Publisher QoS: KEEP_LAST(10), RELIABLE, VOLATILE for the custom publisher.
- Four installed targets: publisher_node, subscriber_node, custom_publisher, custom_subscriber.

## Mental models

A node has a focused job; a package is a build/distribution unit; a workspace groups packages. Sourcing an overlay makes installed packages discoverable. Topic streams are asynchronous, services exchange request/response, actions track long-running goals with progress and cancellation handling.

An executor schedules callbacks; a callback group controls allowed concurrency. A managed lifecycle node adds explicit state transitions. The original examples only use basic rclcpp::spin.

## Reliability compatibility

| Publisher | Subscriber | Compatible for reliability? |
| --- | --- | --- |
| RELIABLE | RELIABLE | Yes |
| RELIABLE | BEST_EFFORT | Yes |
| BEST_EFFORT | BEST_EFFORT | Yes |
| BEST_EFFORT | RELIABLE | No |

Depth is retained history, not Hz. VOLATILE does not retain samples for late joiners; TRANSIENT_LOCAL can retain samples at a live publisher when configured compatibly. Only reliability compatibility was tested here.

## Where to look next

[Complete guide](complete-revision-guide.md), [commands](commands-cheatsheet.md), [interview questions](interview-questions.md), [practical index](practical-index.md), [verification](../VERIFICATION.md).
