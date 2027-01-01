# Part 2 progress

Reviewed 2027-01-01. Module 1 is **in progress**. Categories preserve the distinction between learning, user-reported history and new verification:

- **Studied**: theory covered; implementation not implied.
- **Historically verified**: supplied user account/original revision guide; not independently rerun at the historical time.
- **Verified in repo**: actual copied asset or bounded behavior checked now, with date and command.
- **Implemented, unverified**: file exists without its corresponding runtime test.
- **Planned**: not implemented.
- **Blocked**: exact dependency/evidence prevents a specific check; it does not mean the entire module is blocked.

| Area | Status | Evidence / limitation | Next step |
| --- | --- | --- | --- |
| Modeling, CAD overview, Xacro concepts, tags, joint types, best practices | Studied | Learner-supplied study history; original notes | Apply concepts to follow-on exercises |
| Canonical RRBot | Verified in repo | Copied unchanged; hash and XML/tree validation on 2027-01-01 | Keep original intact |
| URDF validator | Verified in repo | check_urdf succeeds on original and repository model | Visual inspection still needed |
| Kinematic graph | Verified in repo | Newly generated .gv and SVG on 2027-01-01 | Do not label as prior coursework |
| Native package builds | Historically verified | User reports 159-package and targeted three-package build; no rebuild now | Inspect availability instead |
| Required packages and PyQt5 | Verified in repo verification environment | Five packages discoverable; Qt 5.15.18 import; no GUI run | Finish manual visual check |
| GUI/RViz startup | Historically verified | Supplied account; no new screenshot | Confirm final rendered model |
| Retained description, joint states and composed TF | Verified in repo | New headless harness at two configurations on 2027-01-01 | Run manual topic/tf2_echo practice |
| Final RViz rendering and responsive slider motion | Blocked | No confirmed final visual evidence; headless tests cannot establish it | Complete GUI checklist with learner |
| Manual TF display, CLI captures and saved RViz config | Planned | Automated API test is separate evidence | Add TF display and record observations |
| Packaged Xacro, description package/launch, CAD export, existing robots | Planned | No implementation found; xacro and urdf_tutorial absent locally | Add as explicit follow-on work |
| Collision/inertia, simulation, control and sensors | Planned | Canonical model is visual-only | Design and test physical properties later |

See [evidence register](modules/01-robot-3d-modeling/evidence/README.md) for actual outputs and historical command provenance. No module completion percentage or certificate is claimed. Prepared CI changes have not run remotely.
