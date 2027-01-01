# RRBot diagrams

- rrbot-zero-pose.svg: original dimensioned illustration authored for these notes; not runtime evidence.
- rrbot.gv and kinematic-tree.svg: new follow-on graph derived from the canonical URDF with the local urdfdom/Graphviz tools on 2027-01-01.

From repository root after sourcing tools venv and native base:

```bash
export MODEL="$PWD/courses/02-robot-modeling-simulation-control/modules/01-robot-3d-modeling/practicals/01-simple-rrbot/simple_rrbot.urdf"
mkdir -p /tmp/rrbot-tree
cd /tmp/rrbot-tree
urdf_to_graphiz "$MODEL"
dot -Tsvg rrbot.gv -o kinematic-tree.svg
```

These commands were run. The installed historical command spelling urdf_to_graphiz warns that it is deprecated in favor of urdf_to_graphviz, and warns that implicit output naming is deprecated. It still produced rrbot.gv and a temporary rrbot.pdf. Only the derived .gv/SVG are kept here; the temporary graph PDF was not added. For newer tooling, inspect urdf_to_graphviz usage and specify an output prefix explicitly. Do not confuse graph generation with an observed robot in RViz.
