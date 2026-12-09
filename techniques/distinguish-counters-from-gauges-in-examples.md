<!-- catalog
{
  "title": "Distinguish counters from gauges in examples",
  "summary": "State whether each named metric accumulates events or represents a current value.",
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
  "use_when": "A monitoring guide exposes values with different accumulation semantics."
}
-->

# Distinguish counters from gauges in examples

**Use when.** A monitoring guide exposes values with different accumulation semantics.

**Problem.** Treating a cumulative counter as a current value or a gauge as a monotonically increasing count misstates system behavior.

**Practice.** State whether each named metric accumulates events or represents a current value.

**Example (illustrative).** A request total increases while a queue-length gauge can decrease.

**Limits.** Counter resets do not make counters gauges. Do not assume all storage samples retain the original instrument type. The example is illustrative, not an executed result.

**Result to check.** Emit synthetic increasing event counts and a separate current queue-depth series that rises and falls. Inspect the declared types and expected values; use the documented counter rate only on the counter.

**Evidence.** [Prometheus commit-pinned documentation](https://github.com/prometheus/docs/blob/05422021747fe0809176829dd730cf35f01893fe/docs/concepts/metric_types.md). A cumulative counter and a current-value gauge have different allowed changes and query interpretations. Source mechanism inspected; target execution and README adoption remain unverified.
