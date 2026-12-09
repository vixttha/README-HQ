<!-- catalog
{
  "title": "Document trace sampling interpretation",
  "summary": "State the configured sampling policy and explain why absence of a trace does not establish absence of a request.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "telemetry",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A trace pipeline retains only a subset of events."
}
-->

# Document trace sampling interpretation

**Use when.** A trace pipeline retains only a subset of events.

**Problem.** A trace pipeline retains only a subset of events. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the configured sampling policy and explain why absence of a trace does not establish absence of a request.

**Example (illustrative).** A sampled deployment retains a documented portion of candidate traces.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the effective sampling configuration and a controlled signal set.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
