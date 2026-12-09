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

**Limits.** Only share identifiers approved for the target support workflow; trace IDs and request IDs are not universally safe or interchangeable. The example is illustrative, not an executed result.

**Result to check.** Run a synthetic request through two controlled components and compare a documented shareable correlation identifier across their records. Inspect the support example to ensure it contains no authentication token or private payload.

**Evidence.** [OpenTelemetry commit-pinned documentation](https://github.com/open-telemetry/opentelemetry.io/blob/183b94bdc77ff12a9da51b7aeb58eac2492d555c/content/en/docs/concepts/context-propagation/index.md#logs). Context propagation can support correlation between logs and traces when the relevant fields are present. Source mechanism inspected; target execution and README adoption remain unverified.
