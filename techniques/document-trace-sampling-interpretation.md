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

**Problem.** Sampled traces do not represent a complete record of all requests; treating their absence as proof of no activity is misleading.

**Practice.** State the configured sampling policy and explain why absence of a trace does not establish absence of a request.

**Example (illustrative).** A sampled deployment retains a documented portion of candidate traces.

**Limits.** Use a non-production collector and synthetic signals when testing. Sampling and delivery failure can limit evidence; redact credentials and sensitive payload attributes. The illustrative example is not an executed result.

**Result to check.** Inspect the effective sampling configuration and a controlled signal set.

**Evidence.** [Primary research lead](https://opentelemetry.io/docs/concepts/). Proposed documentation adaptation, not an independently executed target check.
