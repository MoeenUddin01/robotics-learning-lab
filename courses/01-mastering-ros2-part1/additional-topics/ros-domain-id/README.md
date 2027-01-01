# ROS_DOMAIN_ID

Status: **Implemented but unverified** for a deliberate cross-domain isolation experiment. The follow-on smoke harness uses domain 87 successfully to avoid the default graph; it does not prove security isolation.

A domain ID separates discovery groups for the usual DDS setup, like selecting a radio channel. It is not authentication, encryption or access control. Nodes that should communicate need consistent domain configuration and compatible middleware/network settings.

From the repository root, set this before starting each process:

```bash
source scripts/setup-environment.sh
export ROS_DOMAIN_ID=87
ros2 run master_ros2_pkg custom_publisher
```

Start custom_subscriber with the same ID in another sourced shell. Exercise: try a different domain in a third shell and record whether discovery and data stop; then restore the same ID and verify recovery. Use appropriate domain ranges for the platform; domain IDs map to network ports and interact with ephemeral port allocation. See official [domain ID guidance](https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Domain-ID.html).

No data? Check environment values in the actual node processes, not just the most recent terminal. Do not confuse a stale CLI daemon graph with direct endpoint connectivity. Self-check: matching domain IDs enable intended discovery but do not guarantee QoS compatibility or protect confidential data.
