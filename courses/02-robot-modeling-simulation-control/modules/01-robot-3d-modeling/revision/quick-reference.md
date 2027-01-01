# Module 1 quick reference

URDF = Unified Robot Description Format. Xacro is XML macro preprocessing that expands to ordinary URDF; no conversion is implemented here.

| Tag / concept | Meaning | Current RRBot |
| --- | --- | --- |
| robot | Named model container | rrbot |
| link | Rigid body or reference frame | world plus three body links |
| visual | Rendered geometry/origin/material | Three box visuals |
| collision | Shape for collision checking | Absent; planned |
| inertial | Mass, center of mass, inertia tensor | Absent; planned |
| joint parent/child | Directed connection | Fixed base plus two revolute joints |
| joint origin xyz/rpy | Zero-position pose relative to parent | 0.1 m, 0.1 m, 1.0 m Z offsets |
| axis | Motion axis in joint frame | Both moving joints along Y |
| limit | Bounds, effort and velocity | Plus/minus 3.14 rad, 10 Nm, 2 rad/s |

## Joint types

| Type | DOF | Motion | Robotics example |
| --- | --- | --- | --- |
| Fixed | 0 | No relative motion | Camera bracket |
| Revolute | 1 | Rotation within position bounds | Elbow |
| Continuous | 1 | Rotation without position bounds | Wheel |
| Prismatic | 1 | Translation along an axis within bounds | Linear actuator |
| Floating | 6 | Three translations and three rotations | Free body |
| Planar | 3 | Two translations in a plane plus rotation normal to it | Planar base model |

## Units and frames

Lengths m, angles rad, mass kg, inertia kg m². Revolute effort Nm and speed rad/s; prismatic effort N and speed m/s. Continuous means no position bounds, not unlimited speed/effort. A visual origin positions geometry relative to a link; a joint origin locates the joint frame relative to its parent.

At zero pose: world Z=0, link1 Z=0.1, link2 Z=0.2, link3 Z=1.2, distal visual tip Z=2.2 m. The visual tip is not a named frame.

## Publisher roles

| Stream | Type | Role |
| --- | --- | --- |
| /robot_description | std_msgs/msg/String | Robot State Publisher sends URDF, reliable/transient-local in this setup |
| /joint_states | sensor_msgs/msg/JointState | Joint publisher/GUI supplies names and positions |
| /tf | tf2_msgs/msg/TFMessage | Dynamic transforms for moving joints |
| /tf_static | tf2_msgs/msg/TFMessage | Fixed transforms |

Robot State Publisher computes forward kinematics; RViz renders geometry with TF. A GUI slider is not physical actuation. [Headless evidence](../evidence/README.md) is verified separately from pending final visual acceptance.
