<!-- catalog
{
  "title": "Distinguish counters from gauges in examples",
  "summary": "State whether each named metric accumulates events or represents a current value.",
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
  "use_when": "A monitoring guide exposes values with different accumulation semantics."
}
-->

# Distinguish counters from gauges in examples

**Use when.** A monitoring guide exposes values with different accumulation semantics.

**Problem.** A monitoring guide exposes values with different accumulation semantics. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State whether each named metric accumulates events or represents a current value.

**Example (illustrative).** A request total increases while a queue-length gauge can decrease.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Observe both fixture metrics across controlled operations.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
