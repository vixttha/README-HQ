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

**Limits.** Match the metric type, units, aggregation period and actual instrumentation. A missing series, reset or sampled observation must not be treated as an unconditional measured zero. The illustrative example is not an executed result.

**Result to check.** Inspect the alert expression and reproduce its trigger with synthetic data.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
