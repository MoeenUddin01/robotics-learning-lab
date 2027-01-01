# Module 1 self-check and interview questions

Original active-recall questions. Describe what you tested separately from what you studied.


## Robot modeling fundamentals

1. **Why keep more than one model?**

   Different questions require different detail; visual geometry alone does not supply mass or dynamics.

2. **Does moving a slider apply torque?**

   No. The joint publisher supplies positions for visualization.

3. **How many DOF does this RRBot have?**

   Two, from the two independent revolute joints.


## CAD tools and export

1. **Does STL alone define joints?**

   No; a surface mesh does not define the robot motion contract.

2. **Why review an exporter result?**

   Units, axes, names, limits and mass properties can be wrong or unsupported.

3. **Was a CAD export performed in this repository?**

   No. This lesson is conceptual.


## URDF and Xacro fundamentals

1. **Does robot_state_publisher require a Xacro template?**

   It consumes a URDF description; Xacro must first be expanded.

2. **What are the three primary structural elements?**

   robot, link and joint.

3. **Can ordinary URDF directly represent every closed-loop mechanism?**

   No; its ordinary kinematic structure is a rooted tree.


## Links, geometry and physical properties

1. **Does visual origin move the link frame?**

   No; it positions the visual relative to that frame.

2. **Must collision geometry match every visual detail?**

   No; simpler faithful approximations often work better.

3. **Are mass and inertia implemented?**

   No. They remain future enhancements.


## Joints, limits and kinematic trees

1. **Why does joint1 affect link3?**

   Link3 is downstream of joint1 in the kinematic chain.

2. **Does continuous mean unlimited torque?**

   No; it means unbounded position angle, not unbounded effort or velocity.

3. **Is link3 origin the visible arm tip?**

   No; the last one-metre visual extends beyond the link3 origin.


## RRBot model and validation

1. **Was the original model overwritten?**

   No; it was read and copied unchanged.

2. **What does parser success establish?**

   The model parses and its link/joint tree is valid for the parser.

3. **Is the generated tree a runtime screenshot?**

   No; it is a diagram derived from the model.


## RViz2 visualization

1. **Why world rather than map?**

   world is the actual root frame in this model; no map transform was provided.

2. **Does opening RViz prove the robot rendered?**

   No. The geometry and movement must be observed separately.

3. **Was the final visual check rerun now?**

   No; it remains pending.


## Robot State Publisher and TF data flow

1. **Which node computes link transforms?**

   Robot State Publisher.

2. **Which topic carries joint angles?**

   /joint_states, plural.

3. **Why two streams into RViz?**

   Geometry comes from the description; poses come from TF.

4. **Does the automated test prove slider movement?**

   No; it uses the non-GUI joint publisher at fixed test configurations.


## Modeling best practices

1. **Why use a description package later?**

   It makes model assets discoverable and reusable through a standard installed package.

2. **Should every project start with all conventional directories?**

   No; add useful directories when real assets exist.

3. **What remains before physics simulation?**

   At least deliberate collision/inertia and simulator integration, with tests appropriate to the chosen engine.


## Evidence honesty

**What can you claim from this lab?**

I preserved my standalone visual-only URDF, validated the copy and verified description/joint-state/TF data through a new headless test. I studied modeling concepts, but final RViz rendering/movement, Xacro, CAD export, packaging, physics and control remain pending or planned. Historical build summaries are user-reported rather than rerun here.
