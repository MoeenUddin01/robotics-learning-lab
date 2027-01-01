# URDF validation troubleshooting

| Problem | Historical resolution | Current scope |
| --- | --- | --- |
| check_urdf: command not found | User installed liburdfdom-tools | Native validator is already available; no install now |
| XML_ERROR_EMPTY_DOCUMENT | Requested model was missing/empty; saved the intended file | Check path, nonzero size and XML before diagnosing geometry |
| Parser succeeds but shape is wrong | Inspect dimensions, origins and axes | Validation is not visual or physical proof |
| Multiple roots, missing child or duplicate names | Correct the model tree | No such defect found in migrated model |

Historical creation/install commands are preserved in [practical 02](../practicals/02-urdf-validation/README.md). New genuine output is in [check-urdf.txt](../evidence/check-urdf.txt); its expected tree matches the learner-reported historical transcript. The original was not edited.

A graph was generated as a new exercise. The available urdf_to_graphiz command warns about deprecated spelling and implicit output naming, but completed; see [diagrams](../practicals/01-simple-rrbot/diagrams/README.md). The current alias is urdf_to_graphviz. Neither graph generation nor parser success establishes collision, inertia, physics or safe joint motion.
