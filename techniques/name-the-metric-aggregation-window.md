<!-- catalog
{
  "title": "Name the metric aggregation window",
  "summary": "State the time window and aggregation operation instead of presenting a changing statistic as timeless.",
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
  "use_when": "A dashboard reports time-dependent aggregates."
}
-->

# Name the metric aggregation window

**Use when.** A dashboard reports time-dependent aggregates.

**Problem.** Comparing rates measured over different windows can create apparent regressions caused only by aggregation choices.

**Practice.** State the time window and aggregation operation instead of presenting a changing statistic as timeless.

**Example (illustrative).** A request-rate value uses the documented recent interval.

**Limits.** Do not present a moving-window result as a timeless constant. Scrape interval, missing samples and reset handling can change results. The example is illustrative, not an executed result.

**Result to check.** Using fixed synthetic samples, evaluate the documented query at an explicit evaluation time with two different supported range windows. Record units, grouping and returned values so the reader can reproduce the intended interpretation.

**Evidence.** [Prometheus commit-pinned documentation](https://github.com/prometheus/prometheus/blob/646552db48a98789cc54f85709b3fa9aebbf1631/docs/querying/functions.md#rate). Range-vector calculations depend on the selected time interval and function. Source mechanism inspected; target execution and README adoption remain unverified.
