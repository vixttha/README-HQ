<!-- catalog
{
  "title": "Distinguish alert condition from incident conclusion",
  "summary": "State the actual triggering condition and the investigation route; do not label every alert a proven outage.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "metrics",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A monitoring alert evaluates a threshold."
}
-->

# Distinguish alert condition from incident conclusion

**Use when.** A monitoring alert evaluates a threshold.

**Problem.** An alert indicates a triggering condition, not necessarily a confirmed outage or its root cause.

**Practice.** State the actual triggering condition and the investigation route; do not label every alert a proven outage.

**Example (illustrative).** A high-latency alert indicates its threshold was exceeded under the defined query.

**Limits.** Do not infer root cause or service-wide failure from the alert alone. Avoid notifying real on-call responders in a fixture. The example is illustrative, not an executed result.

**Result to check.** Evaluate a synthetic threshold rule using known fixture inputs before and after its hold duration. Compare pending and firing results, then follow the documented diagnostic route to distinguish signal from incident.

**Evidence.** [Prometheus commit-pinned documentation](https://github.com/prometheus/prometheus/blob/646552db48a98789cc54f85709b3fa9aebbf1631/docs/configuration/alerting_rules.md#defining-alerting-rules). Alert evaluation identifies matching conditions; pending and firing states do not independently establish an outage. Source mechanism inspected; target execution and README adoption remain unverified.
