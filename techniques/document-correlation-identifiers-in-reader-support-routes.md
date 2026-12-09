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

**Problem.** Support reports without a stable correlation identifier can be difficult to match to the relevant request or trace.

**Practice.** Name the safe identifier users can share and where to locate it without sharing session credentials.

**Example (illustrative).** A synthetic failure displays a request reference that maps to a test trace.

**Limits.** Use a non-production collector and synthetic signals when testing. Sampling and delivery failure can limit evidence; redact credentials and sensitive payload attributes. The illustrative example is not an executed result.

**Result to check.** Follow the reference through the authorized test backend.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
