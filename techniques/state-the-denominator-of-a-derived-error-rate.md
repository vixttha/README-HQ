<!-- catalog
{
  "title": "State the denominator of a derived error rate",
  "summary": "Name the numerator, denominator, observation interval and exclusions so the rate has a clear meaning.",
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
  "use_when": "A dashboard computes a ratio from several metrics."
}
-->

# State the denominator of a derived error rate

**Use when.** A dashboard computes a ratio from several metrics.

**Problem.** A percentage can be misleading when readers cannot determine whether its denominator is requests, users, jobs or another population.

**Practice.** Name the numerator, denominator, observation interval and exclusions so the rate has a clear meaning.

**Example (illustrative).** Failed operations are divided by the defined total operation count.

**Limits.** Match the metric type, units, aggregation period and actual instrumentation. A missing series, reset or sampled observation must not be treated as an unconditional measured zero. The illustrative example is not an executed result.

**Result to check.** Recompute the ratio using the documented fixture values.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
