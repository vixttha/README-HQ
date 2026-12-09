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

**Problem.** A dashboard computes a ratio from several metrics. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the numerator, denominator, observation interval and exclusions so the rate has a clear meaning.

**Example (illustrative).** Failed operations are divided by the defined total operation count.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Recompute the ratio using the documented fixture values.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
