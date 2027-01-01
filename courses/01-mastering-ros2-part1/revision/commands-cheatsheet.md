# ROS 2 Commands Cheat Sheet

Evidence reviewed 2027-01-01. Commands assume Bash and repository-root working directory unless a cd is shown. Commands in planned sections are recipes, not a transcript of completed work.

## Native environment and build

```bash
export ROS_TOOLS_VENV="$HOME/ros2-tools"
export ROS_BASE_SETUP="$HOME/ros2_jazzy/install/setup.bash"
bash scripts/build.sh
source scripts/setup-environment.sh
ros2 pkg prefix master_ros2_pkg
ros2 pkg executables master_ros2_pkg
```

Setup activates the venv, sources the native base, then sources the repository local overlay. Never assume /opt/ros/jazzy exists on the custom native host. Use a fresh terminal rather than mixing the original workspace overlay into validation.

## Run existing examples

Use a separately sourced terminal for each command in a pair. Stop foreground processes with Ctrl+C.

```bash
# Standard pair
ros2 run master_ros2_pkg publisher_node
ros2 run master_ros2_pkg subscriber_node
# Custom pair
ros2 run master_ros2_pkg custom_publisher
ros2 run master_ros2_pkg custom_subscriber
```

## Inspect a live graph

```bash
ros2 node list
ros2 node info /publisher_node
ros2 topic list -t
ros2 topic info /custom_topic --verbose
ros2 topic echo /custom_topic master_ros2_interface/msg/CustomMsg --once
ros2 topic hz /std_string_topic
ros2 interface show master_ros2_interface/msg/CustomMsg
```

Publisher must be running for data inspection. CLI endpoints can change counts. A rate measurement is not a real-time guarantee.

## Reliability probe

```bash
# Run custom_subscriber first; this best-effort offer cannot satisfy it.
ros2 topic pub /custom_topic master_ros2_interface/msg/CustomMsg \
  "{data: qos_probe, number: 7}" --rate 5 --qos-reliability best_effort
# Automated experiment with positive control:
python scripts/smoke-test.py
```

The harness uses domain 87 by default, starts its own nodes, bounds waiting and cleans up processes. Avoid other publishers on that domain. Recorded result: reliable offer/best-effort request receives; reverse pairing warns and does not receive; reliable positive control receives.

## Test and inspect package results

```bash
cd courses/01-mastering-ros2-part1/ros2_ws
colcon test --packages-select master_ros2_interface master_ros2_pkg \
  --return-code-on-test-failure
colcon test-result --verbose
```

Actual package-test result: zero tests, zero errors, zero failures, zero skipped. Use the separate smoke harness for runtime verification.

## Parameters and launch: planned learner work

```bash
# After adding robot_speed to the node:
# ros2 param get /custom_publisher robot_speed
# ros2 param set /custom_publisher robot_speed 0.5
# After creating and installing launch/config assets:
# ros2 launch master_ros2_pkg demo.launch.py
```

## Service environment demo

This uses upstream demo_nodes_cpp, not learner-written coursework. In a second sourced shell, run the call after starting the server.

```bash
ros2 run demo_nodes_cpp add_two_ints_server
ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 2, b: 3}"
```

Observed environment demo result: AddTwoInts_Response(sum=5). This tests the installed upstream demo only.

## Actions and lifecycle: planned learner work

```bash
ros2 interface show example_interfaces/action/Fibonacci
# Requires a future /fibonacci server:
# ros2 action send_goal /fibonacci example_interfaces/action/Fibonacci \
#   "{order: 5}" --feedback
# Requires a future managed lifecycle node:
# ros2 lifecycle get /managed_robot
# ros2 lifecycle set /managed_robot configure
# ros2 lifecycle set /managed_robot activate
```

The local Fibonacci interface exists; no learner server exists. Some other distributions/tutorial versions use action_tutorials_interfaces instead; inspect the available interfaces first.

## Domain and future synchronization

```bash
export ROS_DOMAIN_ID=87  # Set identically in each participating shell before nodes.
python3 scripts/sync-source.py  # Preview only.
# python3 scripts/sync-source.py --apply  # After reviewing the preview.
```

The sync tool copies recognized source/config files without deleting either tree. Review the diff and rerun checks before committing. See [scripts](../../../scripts/README.md) and [references](../../../resources/references.md).
