<!-- catalog
{
  "title": "Explain trace span relationship semantics",
  "summary": "Describe what the actual relationship represents and distinguish asynchronous linkage from a strictly nested call.",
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
  "use_when": "A trace depicts operations related by parentage or links."
}
-->

# Explain trace span relationship semantics

**Use when.** A trace depicts operations related by parentage or links.

**Problem.** Parent-child span relationships and links may convey different causal or association semantics.

**Practice.** Describe what the actual relationship represents and distinguish asynchronous linkage from a strictly nested call.

**Example (illustrative).** A background job links to its initiating operation rather than remaining a synchronous child.

**Limits.** Use a non-production collector and synthetic signals when testing. Sampling and delivery failure can limit evidence; redact credentials and sensitive payload attributes. The illustrative example is not an executed result.

**Result to check.** Inspect the emitted fixture span relationships.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
