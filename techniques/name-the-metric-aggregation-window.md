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

**Problem.** A dashboard reports time-dependent aggregates. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the time window and aggregation operation instead of presenting a changing statistic as timeless.

**Example (illustrative).** A request-rate value uses the documented recent interval.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the dashboard query with the stated window.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
