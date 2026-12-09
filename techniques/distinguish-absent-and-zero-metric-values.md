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

**Problem.** A metrics query may return no series. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain when a missing value indicates missing telemetry rather than a measured zero.

**Example (illustrative).** A stopped exporter yields no current sample, distinct from a live zero count.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare a live idle fixture with one whose exporter is unavailable.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
