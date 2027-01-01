# Primary references

Checked on 2027-01-01. Write original notes and link to sources rather than copying slides or paid course handouts. Some docs.ros.org pages blocked automated access during preparation; the official documentation source repository was used for cross-checking.

| Source | Use |
| --- | --- |
| [ROS 2 Jazzy documentation](https://docs.ros.org/en/jazzy/) | Distribution-specific tutorials and concepts |
| [Jazzy Ubuntu binary installation](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html) | Noble 24.04 binary environment used as CI target |
| [Jazzy documentation source](https://github.com/ros2/ros2_documentation/tree/jazzy) | Primary documentation source when the rendered site blocks access |
| [QoS concepts](https://docs.ros.org/en/jazzy/Concepts/Intermediate/About-Quality-of-Service-Settings.html) | Offered/requested compatibility, history and durability |
| [QoS source](https://github.com/ros2/ros2_documentation/blob/jazzy/source/Concepts/Intermediate/About-Quality-of-Service-Settings.rst) | Cross-check for reliability compatibility |
| [ROS 2 design](https://design.ros2.org/) | Architecture and design rationale |
| [Fast DDS](https://fast-dds.docs.eprosima.com/en/latest/) | Vendor documentation; choose the version matching an installed build |
| [Cyclone DDS](https://cyclonedds.io/docs/) | Alternative DDS implementation documentation |
| [rmw_zenoh](https://github.com/ros2/rmw_zenoh) | Zenoh-backed RMW and its setup requirements |
| [setup-ros action](https://github.com/ros-tooling/setup-ros) | CI environment setup |
| [Mastering ROS 2 specialization](https://www.coursera.org/specializations/packt-mastering-ros-2-for-robotics-programming) | Confirmed public course family page |
| [ROS 2 Foundations course](https://www.coursera.org/learn/packt-ros-2-foundations-architecture-programming-and-core-concepts-4ztwg) | Candidate Part 1 match; learner confirmation pending |

The Part 1 course label in this repository remains provisional. These personal practicals are not a reproduction of the official course module structure. External pages can change; local source inspection and the verification report establish what this repository actually implements.

## Part 2 modeling sources

Checked 2027-01-01. The course title and Module 1 heading match the public course landing page. The nine repository study headings are personal organization. Some rendered ROS documentation URLs returned an anti-bot denial; official source repositories and locally installed package source were also inspected. A blocked automated fetch is not evidence that a documentation link is invalid.

| Primary source | Use |
| --- | --- |
| [Part 2 course](https://www.coursera.org/learn/packt-robot-modeling-simulation-and-control-with-ros-2-4cl0j) | Confirmed course and current module identity; no paid material copied |
| [Jazzy URDF tutorials](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/URDF/URDF-Main.html) | Robot-description concepts and visualization |
| [URDF package docs](https://docs.ros.org/en/jazzy/p/urdf/) | URDF parser ecosystem |
| [Robot State Publisher docs](https://docs.ros.org/en/jazzy/p/robot_state_publisher/) / [official Jazzy source](https://github.com/ros/robot_state_publisher/tree/jazzy) | Description QoS, joint-state input, transforms and parameters |
| [Joint State Publisher docs](https://docs.ros.org/en/jazzy/p/joint_state_publisher/) / [official source](https://github.com/ros/joint_state_publisher) | Joint-state generation and GUI relationship; local tag 2.4.0 inspected |
| [Xacro docs](https://docs.ros.org/en/jazzy/p/xacro/) / [official source](https://github.com/ros/xacro) | XML macro processing; local implementation still planned |
| [RViz2 docs](https://docs.ros.org/en/jazzy/p/rviz2/) | Visual displays and frame configuration |
| [Jazzy TF2 tutorials](https://docs.ros.org/en/jazzy/Tutorials/Intermediate/Tf2/Tf2-Main.html) | Coordinate transforms and inspection |

The learner-authorized original RRBot revision PDF is a preserved personal artifact, not a publisher/course handout. Its current provenance and historical limitations are recorded in the Part 2 evidence register. No CAD exporter, simulator or IDE-extension installation is inferred from these reference links.
