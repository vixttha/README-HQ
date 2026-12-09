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

**Problem.** A scheduled job exposes an operational timestamp. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain whether the metric reflects last start, last successful completion or another event.

**Example (illustrative).** A freshness panel uses the last successful completion timestamp.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Trigger a successful and failed fixture run and inspect which timestamps change.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
