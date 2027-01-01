# Lab scripts

These scripts and the CI workflow are new follow-on tooling. They were not part of the original coursework. Run commands from the repository root unless stated otherwise.

## Native ROS setup and build

`bash scripts/build.sh` activates `ROS_TOOLS_VENV` (default `~/ros2-tools`), sources `ROS_BASE_SETUP` (default `~/ros2_jazzy/install/setup.bash`) and builds the two repository packages with colcon. It does not source or modify the original workspace. Use a fresh shell so an existing original overlay does not leak into the environment.

`source scripts/setup-environment.sh` activates the venv, sources the base and then the repository `install/local_setup.bash` if it exists. Source it in every terminal, including after building. It sends ROS logs to the repository's ignored workspace log directory. Executing this script as a child process intentionally fails with an explanation, since it cannot change its parent shell.

The exact underlying build command is:

```bash
cd courses/01-mastering-ros2-part1/ros2_ws
colcon build --symlink-install --packages-up-to master_ros2_pkg
```

## Runtime verification

```bash
source scripts/setup-environment.sh
python scripts/smoke-test.py
```

Requires built repository packages, rclpy and standard Python libraries. The harness refuses to test a package prefix outside this repository, uses domain 87 by default, starts temporary node processes, waits with timeouts and stops them. Avoid other publishers on this test domain. It checks both original messaging pairs, reliable-to-best-effort delivery, the incompatible reverse direction and a reliable positive control. It does not test latency bounds, durability, service/action implementations or a physical robot. UDP discovery and shared-memory access must be allowed by the execution environment.

Package `colcon test` currently reports zero tests; do not substitute that result for the separate runtime harness. The CI workflow uses packaged Jazzy on Ubuntu 24.04 and invokes the same smoke harness after building; it has not been run remotely yet.

## Future source sync

```bash
python3 scripts/sync-source.py
# Only after reviewing the preview:
python3 scripts/sync-source.py --apply
```

Default source is `~/robotics_ws/master_ros2/src`; use `--source PATH` to change it. Only the two known packages and recognized source/configuration suffixes are copied. Dotfiles, generated directories and symlinks are excluded or rejected. No files are deleted, and the original tree is never written. Preview and review the Git diff: `--apply` can replace repository source files, including any later local repairs. The initial `source-manifest.json` is a historical snapshot, not automatically updated by sync. Rebuild, test and update progress after syncing.

## Reproducible revision PDF build

The renderer consumes editable Markdown masters in the course revision directory. It uses ReportLab and DejaVu fonts, not the ROS Python runtime. A separate document-tools venv avoids disturbing the ROS ABI environment:

```bash
python3 -m venv .venv-docs
source .venv-docs/bin/activate
python -m pip install -r scripts/pdf-requirements.txt
# On Ubuntu if fonts are missing: sudo apt install fonts-dejavu-core
python scripts/build-revision-pdfs.py
```

The default font directory is `/usr/share/fonts/truetype/dejavu`; set `LAB_PDF_FONT_DIR` to a directory containing DejaVuSans.ttf, DejaVuSans-Bold.ttf and DejaVuSansMono.ttf on other platforms. The PDF script resolves repository paths itself and uses invariant metadata for reproducible output with the same inputs, ReportLab version and fonts. No network downloads occur during rendering. It supports the subset of Markdown used by these master notes, not arbitrary GitHub Markdown/Mermaid.

For layout inspection use Poppler (`pdftoppm -scale-to 1200 -png INPUT.pdf OUTPUT_PREFIX`) and review the images; `pdfinfo` reports page counts. Regenerate from Markdown rather than editing PDFs. Only authored revision PDFs are intentionally tracked.

## Part 2 standalone RRBot follow-on smoke test

Use a fresh shell with only the tools venv and native base; the Part 1 setup script intentionally adds its own overlay and is unnecessary for Module 1.

```bash
source ~/ros2-tools/bin/activate
source ~/ros2_jazzy/install/setup.bash
ROS_LOG_DIR=/tmp/rrbot-test-logs python scripts/smoke-test-rrbot.py
```

Requires installed robot_state_publisher, joint_state_publisher, rclpy, TF2 Python support and their interfaces. This new harness uses domain 96 by default, starts only its own non-GUI publisher processes and stops them in cleanup. Keep that domain free of other publishers. Each observation has a 15-second bound. It checks retained URDF content, two joint positions, static base height and composed link3 translation/orientation at zero and nonzero angles. Its analytic expectations are specific to the unchanged standalone RRBot dimensions; a deliberate model change needs revised expectations.

This is scoped new follow-on verification, not historical coursework or evidence of GUI rendering, slider interaction, dynamics or physical control. The local file-argument fallback for robot_state_publisher was tested; it is deprecated in favor of a robot_description parameter. Current CI adds only check_urdf parsing for the standalone model and preserves Part 1 checks; it does not claim to run this headless test or a GUI test remotely. See [Module 1 evidence](../courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/evidence/README.md).
