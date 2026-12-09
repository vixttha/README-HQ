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

**Limits.** A small sample is not proof of a statistical sampling guarantee. Missing traces may also result from export failure or filtering. The example is illustrative, not an executed result.

**Result to check.** Run known synthetic requests under the documented sampler configuration, compare application request counts with retained traces and inspect the configured decision point. Explain why some requests have no trace.

**Evidence.** [OpenTelemetry commit-pinned documentation](https://github.com/open-telemetry/opentelemetry.io/blob/183b94bdc77ff12a9da51b7aeb58eac2492d555c/content/en/docs/concepts/sampling/index.md). Sampling controls which traces or spans proceed through the telemetry pipeline; head and tail decisions differ. Source mechanism inspected; target execution and README adoption remain unverified.
