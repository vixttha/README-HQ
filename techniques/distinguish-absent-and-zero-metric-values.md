<!-- catalog
{
  "title": "Distinguish absent and zero metric values",
  "summary": "Explain when a missing value indicates missing telemetry rather than a measured zero.",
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
  "use_when": "A metrics query may return no series."
}
-->

# Distinguish absent and zero metric values

**Use when.** A metrics query may return no series.

**Problem.** A missing metric can be interpreted as zero traffic or zero failures even though collection has stopped.

**Practice.** Explain when a missing value indicates missing telemetry rather than a measured zero.

**Example (illustrative).** A stopped exporter yields no current sample, distinct from a live zero count.

**Limits.** Do not coerce missing telemetry to zero without an explicit justified policy. Distinguish a failed scrape from a legitimate zero. The example is illustrative, not an executed result.

**Result to check.** Use a disposable metrics fixture with one zero-valued series and a separate absent series. Query both and compare the returned sample sets; use `absent()` where the documented engine supports it.

**Evidence.** [Prometheus commit-pinned documentation](https://github.com/prometheus/prometheus/blob/646552db48a98789cc54f85709b3fa9aebbf1631/docs/querying/functions.md#absent). The absence of a series and a numeric zero are different query results. Source mechanism inspected; target execution and README adoption remain unverified.
