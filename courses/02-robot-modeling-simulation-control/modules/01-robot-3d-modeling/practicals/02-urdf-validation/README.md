# Practical 02 — URDF validation

**Verified in repo, 2027-01-01.** The original and repository copy both parse with the expected root/descendant tree. The [canonical URDF](../01-simple-rrbot/simple_rrbot.urdf) was not repaired or replaced.

Commands assume a fresh Bash terminal at the repository root. For this module source only the tools venv and native base (example local paths):

```bash
source ~/ros2-tools/bin/activate
source ~/ros2_jazzy/install/setup.bash
export MODEL="$PWD/courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/practicals/01-simple-rrbot/simple_rrbot.urdf"
```

Do not source the Part 1 overlay for this standalone model. No colcon package is needed to parse URDF. All participating terminals need matching domain configuration; automated checks use isolated domain 96 and temporary logs. GUI commands require a desktop/display and are manual practice unless explicitly recorded as verified.

```bash
check_urdf "$MODEL"
cmp ~/robotics_ws/simple_rrbot.urdf "$MODEL"
```

The original file must be present for cmp; no output and exit 0 indicates identical bytes. [Saved genuine validator output](../../evidence/check-urdf.txt) is from the repository copy. [The source manifest](../../evidence/source-manifest.json) records SHA-256 values.

Historical creation commands, supplied by the learner rather than rerun now:

```bash
cd ~/robotics_ws
nano simple_rrbot.urdf
sudo apt update
sudo apt install liburdfdom-tools
find ~/robotics_ws -name "simple_rrbot.urdf"
check_urdf simple_rrbot.urdf
```

The historical reported output matches the root world -> link1 -> link2 -> link3 chain. No apt command or original-file editor was run during this integration. The validator is already available in the native source installation.

A parseable tree does not prove correct geometry, collision, mass/inertia or safe physical motion. See [the graph exercise](../01-simple-rrbot/diagrams/README.md) for a newly executed follow-on task. Try an intentionally broken model only in a temporary copy, never by overwriting the canonical/original files.
