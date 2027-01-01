# Learning progress

Evidence reviewed on **2027-01-01**. Status describes practical evidence, not course completion or mastery.

- **Verified:** scoped behavior was exercised successfully in the repository copy. Untested exercises within that lesson stay unverified.
- **Implemented but unverified:** source exists, but the complete practical has not been exercised.
- **Planned:** no corresponding learner implementation was found. Original notes may explain a planned concept without implying implementation.

| Lesson | Status | Evidence | Next step | Last verified date |
| --- | --- | --- | --- | --- |
| [01 ROS 2 fundamentals](lessons/01-ros2-fundamentals/README.md) | Implemented but unverified | Two packages build; turtlesim installed, GUI not run | Run turtlesim square and CLI exercise | — |
| [02 Nodes and topics](lessons/02-nodes-and-topics/README.md) | Verified | Standard string receipt | Inspect two-subscriber graph | 2027-01-01 |
| [03 C++ publishers, subscribers and timers](lessons/03-cpp-pub-sub/README.md) | Verified | Four executables compile; standard pair receives | Add sequence counter as a new extension | 2027-01-01 |
| [04 Custom message interfaces](lessons/04-custom-messages/README.md) | Verified | Generated CustomMsg and Hello Robot, 42 receipt | Add timestamp as a new extension | 2027-01-01 |
| [05 Quality of Service](lessons/05-qos/README.md) | Verified | Reliability compatibility plus positive control | Test history and durability separately | 2027-01-01 |
| [06 Parameters](lessons/06-parameters/README.md) | Planned | No parameter implementation | Implement and validate robot_speed | — |
| [07 Launch files and YAML configuration](lessons/07-launch-and-yaml/README.md) | Planned | No launch or YAML files | Complete parameters; add installed launch/YAML | — |
| [08 Services and request/response](lessons/08-services/README.md) | Planned | No learner service server/client | Implement server; test with CLI | — |
| [09 Actions, feedback and cancellation](lessons/09-actions/README.md) | Planned | Interface installed; no learner action server/client | Implement server; test goal/feedback/cancel | — |
| [10 Executors, callback groups and lifecycle](lessons/10-executors-lifecycle/README.md) | Planned | Simple spin only; no comparison or managed node | Add measured executor and lifecycle exercises | — |

The [verification report](VERIFICATION.md) records build, smoke tests, zero package tests, environment and limitations. No course percentage or certificate is claimed. CI is prepared but unrun remotely. Future roadmap subjects are planned only.
