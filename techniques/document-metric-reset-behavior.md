<!-- catalog
{
  "title": "Document metric reset behavior",
  "summary": "Explain the reset condition and the supported interpretation across process lifetimes.",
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
  "use_when": "An accumulating metric can reset when its process restarts."
}
-->

# Document metric reset behavior

**Use when.** An accumulating metric can reset when its process restarts.

**Problem.** A process restart can reset a counter and produce nonsensical negative rates if the reset is ignored.

**Practice.** Explain the reset condition and the supported interpretation across process lifetimes.

**Example (illustrative).** A fixture counter restarts at its initial value after restarting the test process.

**Limits.** Match the metric type, units, aggregation period and actual instrumentation. A missing series, reset or sampled observation must not be treated as an unconditional measured zero. The illustrative example is not an executed result.

**Result to check.** Inspect the counter before and after a controlled restart.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
