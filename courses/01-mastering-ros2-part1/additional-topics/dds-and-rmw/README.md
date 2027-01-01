# DDS and RMW

Status: **Implemented but unverified** for backend comparison. The inspected default backend is rmw_fastrtps_cpp, and messaging tests passed with it. No Cyclone DDS or Zenoh comparison was run.

ROS client libraries expose node/topic APIs; rcl and the RMW abstraction bridge these to a middleware implementation. DDS is a data-centric publish/subscribe standard. Fast DDS and Cyclone DDS are different implementations. Zenoh is a different middleware technology; rmw_zenoh is an alternative RMW path, not a DDS vendor.

```mermaid
flowchart LR
  A[rclcpp / rclpy] --> B[rcl / rmw]
  B --> C[rmw_fastrtps_cpp]
  C --> D[Fast DDS]
  B --> E[rmw_cyclonedds_cpp]
  E --> F[Cyclone DDS]
  B --> G[rmw_zenoh_cpp]
  G --> H[Zenoh]
```

From the repository root after `source scripts/setup-environment.sh`:

```bash
python -c 'from rclpy.utilities import get_rmw_implementation_identifier; print(get_rmw_implementation_identifier())'
# Only if the backend is installed, in a fresh terminal before starting nodes:
# export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
```

Observed identifier: rmw_fastrtps_cpp. Do not set a backend just because its name appears here; it must be built/installed. Changing backends while reusing an old CLI daemon can confuse graph inspection. Prefer fresh, consistently configured terminals and stop only a daemon you own. Middleware discovery also depends on domain IDs and network configuration. Zenoh deployments may need a router according to that backend's configuration.

Exercise: repeat the same publisher/subscriber test with a second installed backend and record its version and result. Self-check: RMW is the abstraction; DDS is a standard; Fast DDS is an implementation. See [primary references](../../../../resources/references.md).
