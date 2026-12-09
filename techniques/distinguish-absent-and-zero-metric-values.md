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

**Limits.** Match the metric type, units, aggregation period and actual instrumentation. A missing series, reset or sampled observation must not be treated as an unconditional measured zero. The illustrative example is not an executed result.

**Result to check.** Compare a live idle fixture with one whose exporter is unavailable.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
