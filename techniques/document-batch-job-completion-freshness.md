<!-- catalog
{
  "title": "Document batch job completion freshness",
  "summary": "Explain whether the metric reflects last start, last successful completion or another event.",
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
  "use_when": "A scheduled job exposes an operational timestamp."
}
-->

# Document batch job completion freshness

**Use when.** A scheduled job exposes an operational timestamp.

**Problem.** A successful job from yesterday can appear healthy when its scheduled output is now stale.

**Practice.** Explain whether the metric reflects last start, last successful completion or another event.

**Example (illustrative).** A freshness panel uses the last successful completion timestamp.

**Limits.** Match the metric type, units, aggregation period and actual instrumentation. A missing series, reset or sampled observation must not be treated as an unconditional measured zero. The illustrative example is not an executed result.

**Result to check.** Trigger a successful and failed fixture run and inspect which timestamps change.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
