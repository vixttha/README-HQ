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

**Limits.** Match the metric type, units, aggregation period and actual instrumentation. A missing series, reset or sampled observation must not be treated as an unconditional measured zero. The illustrative example is not an executed result.

**Result to check.** Compare the dashboard query with the stated window.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
