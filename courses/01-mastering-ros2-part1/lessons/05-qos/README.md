# Quality of Service

## Completion status

**Verified**. Reliability experiment verified by the new harness on 2027-01-01. History/durability behavior is explained but its experiments are planned.

Scope and actual tests: [verification report](../../VERIFICATION.md). Practical numbering is a personal roadmap, not official course numbering.

## Learning objectives

- Distinguish offered and requested QoS.
- Predict reliability compatibility.
- Explain history/depth and durability.

## Explanation and robot analogy

QoS describes communication expectations. A publisher offers a policy and a subscriber requests one. A best-effort source cannot satisfy a reliable request; a reliable source can satisfy a best-effort request. A robot camera may favor fresh frames over retransmission, whereas a low-rate status channel may favor reliable delivery. Reliability alone does not ensure a functioning safety system.

## Terminology

RELIABLE: delivery with retransmission under middleware constraints. BEST_EFFORT: send without that delivery guarantee. KEEP_LAST depth: retain a bounded recent history. VOLATILE: do not retain samples for late joiners. TRANSIENT_LOCAL: retain history at a live publisher for compatible late subscribers.

## Code and evidence links

- [explicit reliable/volatile publisher](../../ros2_ws/src/master_ros2_pkg/src/custom_publisher.cpp)
- [default reliable subscriber](../../ros2_ws/src/master_ros2_pkg/src/custom_subscriber.cpp)

The test code is a [new follow-on harness](../../../../scripts/smoke-test.py), not original coursework.

| Publisher offer | Subscriber request | Reliability compatibility |
| --- | --- | --- |
| RELIABLE | RELIABLE | Yes |
| RELIABLE | BEST_EFFORT | Yes |
| BEST_EFFORT | BEST_EFFORT | Yes |
| BEST_EFFORT | RELIABLE | No |

## Commands and prerequisites

Commands start at the repository root in Bash. Build first with `bash scripts/build.sh`, then run `source scripts/setup-environment.sh` in **each** terminal. The script activates the tools venv, sources the native base and adds the repository overlay. Use a fresh terminal rather than sourcing the original workspace overlay. For two terminals, use the same `ROS_DOMAIN_ID` (leave it unset in both or choose the same value). Planned commands need their stated implementation/dependencies first.

```bash
# New follow-on harness; from the repository root:
python scripts/smoke-test.py
# With custom nodes running, inspect configured endpoints:
ros2 topic info /custom_topic --verbose
# Example CLI best-effort probe against reliable custom_subscriber:
ros2 topic pub /custom_topic master_ros2_interface/msg/CustomMsg \
  "{data: qos_probe, number: 7}" --rate 5 --qos-reliability best_effort
```

## Expected or observed results

Observed: RELIABLE offer -> BEST_EFFORT request received Hello Robot, 42. BEST_EFFORT offer -> RELIABLE request produced an incompatible-QoS RELIABILITY warning and no Received line during a six-second window. Switching the test publisher to RELIABLE produced Received: QoS probe, 7. These are bounded local observations, not packet-loss benchmarks.

## Common errors and fixes

Graph discovery with no data: inspect QoS compatibility; discovery does not imply matching data endpoints. Unexpected old samples: examine durability and publisher lifetime. Depth is a queue/history limit, not a publish rate.

## Small exercise

Predict all four reliability pairings, then repeat with one topic at a time. Extend the harness to test TRANSIENT_LOCAL late joining, labeled as new work.

## Self-check questions and answers

1. **Is RELIABLE publisher -> BEST_EFFORT subscriber compatible?**

   Yes for reliability, provided other policies also match.

2. **Is BEST_EFFORT publisher -> RELIABLE subscriber compatible?**

   No; the offer cannot meet the request.

3. **Does depth 10 mean 10 Hz?**

   No; depth bounds retained samples, while timers and workload determine rate.

4. **Was durability late-joining tested?**

   No. Only reliability compatibility was exercised here.

## References

See [official sources](../../../../resources/references.md). Explanations here are original revision notes, not copied course lecture material.
