<!-- catalog
{
  "title": "Explain trace context propagation boundaries",
  "summary": "Describe where context is propagated and where correlation is not supported or deliberately stopped.",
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
  "use_when": "A request crosses several services."
}
-->

# Explain trace context propagation boundaries

**Use when.** A request crosses several services.

**Problem.** A request crosses several services. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe where context is propagated and where correlation is not supported or deliberately stopped.

**Example (illustrative).** An instrumented test service forwards context to a second service; an uninstrumented hop is a gap.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the trace relationship for a controlled request.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
