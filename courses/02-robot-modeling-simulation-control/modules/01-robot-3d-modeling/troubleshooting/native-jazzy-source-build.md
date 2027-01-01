# Native source-built Jazzy: historical troubleshooting

Status: **Historically verified** for the supplied build sessions, **Verified in repo verification environment** for current availability checks. Exact historical event dates were not supplied. This is a preserved learner account, not a build log generated now. Current inspection date: 2027-01-01.

## Current inspection

System and tools-venv Python both report 3.14.4. colcon and rosdep are discoverable after activating the tools venv. The native source install provides check_urdf, urdf_to_graphiz, rviz2, robot_state_publisher, joint_state_publisher, joint_state_publisher_gui and python_qt_binding. PyQt5 imports and reports Qt 5.15.18; pyvenv.cfg currently has include-system-site-packages = true. The existing joint_state_publisher checkout identifies tag 2.4.0. xacro and urdf_tutorial were absent from the current package list.

Nothing here authorizes reinstalling the base, changing the venv, cloning into it again or launching a large rebuild. Ubuntu 26.04/Python 3.14 is a custom source environment, distinct from the separate Ubuntu 24.04/Jazzy CI target. No native /opt/ros/jazzy assumption is used.

## Historical Robot State Publisher build — not rerun

```bash
source ~/ros2-tools/bin/activate
source ~/ros2_jazzy/install/setup.bash
cd ~/ros2_jazzy
colcon list | grep -E 'robot_state_publisher|joint_state_publisher'
colcon build --symlink-install \
  --packages-up-to robot_state_publisher \
  --executor sequential --cmake-args -DBUILD_TESTING=OFF
source install/setup.bash
ros2 pkg list | grep robot_state_publisher
```

User-reported summary: **159 packages finished in 23 min 10 s**, 112 had stderr output including warnings, with no package failures reported in the final summary. This summary is historical evidence; no new 159-package build was attempted.

## Historical joint publisher checkout — do not clone again

```bash
cd ~/ros2_jazzy/src/ros
git clone -b ros2 https://github.com/ros/joint_state_publisher.git
cd joint_state_publisher
git checkout 2.4.0
```

A requested jazzy branch was unavailable in that session; remote branches/tags were inspected and ros2 plus tag 2.4.0 was chosen. A tag checkout normally produces detached HEAD. This is the historical working selection, not a claim about the latest or official Jazzy release. python_qt_binding source already existed under src/ros-visualization/python_qt_binding.

## Historical Qt diagnosis — not an automatic edit recipe

The system interpreter could import PyQt5, while the venv initially could not. Both reported Python 3.14.4. The user enabled access to system packages in that existing venv, then the import worked:

```bash
python --version
/usr/bin/python3 --version
/usr/bin/python3 -c "from PyQt5 import QtCore; print(QtCore.QT_VERSION_STR)"
sed -i 's/include-system-site-packages = false/include-system-site-packages = true/' \
  ~/ros2-tools/pyvenv.cfg
deactivate
source ~/ros2-tools/bin/activate
source ~/ros2_jazzy/install/setup.bash
python -c "from PyQt5 import QtCore, QtWidgets; print(QtCore.QT_VERSION_STR)"
```

These are historical commands, not commands run during this integration. Enabling system site packages reduces venv isolation; matching Python version numbers alone does not guarantee compatibility of every compiled dependency. Inspect paths, ABI and imports before considering any change. No venv edit was made now.

## Historical dependency diagnosis

From the ROS source workspace:

```bash
rosdep check --from-paths \
  src/ros/joint_state_publisher \
  src/ros-visualization/python_qt_binding \
  --ignore-src --rosdistro jazzy --os=ubuntu:noble
```

Reported unresolved keys/packages included libpyside2-dev, libshiboken2-dev, python3-pyside2.qtsvg, python3-sip-dev and shiboken2. The functioning PyQt5 route was used for this particular build instead of blindly installing them. The Noble override was diagnostic only: it does not make Ubuntu 24.04 packages compatible with Ubuntu 26.04 or prove all rosdep dependencies are satisfied. This rosdep check was not rerun now.

## Historical targeted build

```bash
cd ~/ros2_jazzy
colcon build --symlink-install \
  --packages-select python_qt_binding joint_state_publisher joint_state_publisher_gui \
  --executor sequential --cmake-args -DBUILD_TESTING=OFF
source install/setup.bash
ros2 pkg list | grep -E 'rviz2|robot_state_publisher|joint_state_publisher|python_qt_binding'
```

User-reported summary: **3 packages finished in 16.8 seconds** with deprecation warnings and no reported failures; all five target packages appeared. The current package lookup corroborates availability, not the timing or result of a new rebuild.

--packages-select limits the selected packages and assumes dependencies are already available; --packages-up-to includes the selected package's workspace dependencies. stderr may contain warnings from successful builds. Read exit status and the final build summary rather than equating any stderr with failure. Ask before system changes or a large rebuild; neither was needed for this migration.
