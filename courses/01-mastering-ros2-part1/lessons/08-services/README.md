# Services and request/response

## Completion status

**Planned**. No service implementation in the migrated source. Any external demo check is environment evidence only.

Scope and actual tests: [verification report](../../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Distinguish a service from a topic.
- Read AddTwoInts request/response fields.
- Call a service with the CLI.

## Explanation and robot analogy

A service pairs one request with one response. It suits quick operations such as asking a robot to reset an internal counter. Long-running work with progress and cancellation fits an action better. AddTwoInts is a teaching interface: request fields a and b are int64, and the response contains int64 sum.

## Terminology

Client: sends a request. Server: implements the operation. Request: input fields. Response: returned fields. Future: handle for a result that may arrive later.

## Code and evidence links

- [current target inventory, with no service executable](../../ros2_ws/src/master_ros2_pkg/CMakeLists.txt)

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# Optional upstream demo, not learner-written coursework:
# Requires demo_nodes_cpp in the base installation.
ros2 run demo_nodes_cpp add_two_ints_server
# Second sourced terminal:
ros2 service list -t
ros2 interface show example_interfaces/srv/AddTwoInts
ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 2, b: 3}"
```

## Expected or observed results

Observed environment demo: the upstream demo_nodes_cpp server and CLI request with a: 2, b: 3 returned AddTwoInts_Response(sum=5). The copied learner packages contain no service server or C++ client. Upstream demo availability does not change this lesson's implementation status.

## Common errors and fixes

Waiting for service: start the server, align domain IDs and confirm the service name/type. YAML parsing error: quote the request map. Deadlock in a callback: avoid blocking on a response handled by the same unavailable executor/group.

## Small exercise

Implement a learner-written AddTwoInts server as new follow-on work, then test positive, negative and zero values through the CLI before adding a C++ client.

## Self-check questions and answers

1. **Why not use a service for a live camera stream?**

   A topic models a continuous stream without a separate request for every sample.

2. **Where does sum come from?**

   The server computes it; the interface only defines the contract.

3. **Was a C++ service client found?**

   No; neither a server nor a client exists in the learner source.

## References

See [official sources](../../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.
