<!-- catalog
{
  "title": "Document correlation identifiers in reader support routes",
  "summary": "Name the safe identifier users can share and where to locate it without sharing session credentials.",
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
  "use_when": "A support workflow uses request or trace identifiers."
}
-->

# Document correlation identifiers in reader support routes

**Use when.** A support workflow uses request or trace identifiers.

**Problem.** A support workflow uses request or trace identifiers. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the safe identifier users can share and where to locate it without sharing session credentials.

**Example (illustrative).** A synthetic failure displays a request reference that maps to a test trace.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Follow the reference through the authorized test backend.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
