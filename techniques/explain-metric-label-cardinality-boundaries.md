<!-- catalog
{
  "title": "Explain metric label cardinality boundaries",
  "summary": "Name bounded label dimensions and identify unsupported high-cardinality identifiers.",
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
  "use_when": "A metric has labels whose value space affects resource usage."
}
-->

# Explain metric label cardinality boundaries

**Use when.** A metric has labels whose value space affects resource usage.

**Problem.** A metric has labels whose value space affects resource usage. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name bounded label dimensions and identify unsupported high-cardinality identifiers.

**Example (illustrative).** Use an operation category as a label rather than a unique request identifier.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect a representative metric series set and its configured label dimensions.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
