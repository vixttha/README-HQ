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

**Problem.** Trace context can be lost at a boundary, causing related operations to appear as independent requests.

**Practice.** Describe where context is propagated and where correlation is not supported or deliberately stopped.

**Example (illustrative).** An instrumented test service forwards context to a second service; an uninstrumented hop is a gap.

**Limits.** Use a non-production collector and synthetic signals when testing. Sampling and delivery failure can limit evidence; redact credentials and sensitive payload attributes. The illustrative example is not an executed result.

**Result to check.** Inspect the trace relationship for a controlled request.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
