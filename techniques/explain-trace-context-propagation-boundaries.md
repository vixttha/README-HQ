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

**Limits.** Do not propagate sensitive baggage to untrusted destinations. Context correlation is not authorization or proof that every intermediate service was instrumented. The example is illustrative, not an executed result.

**Result to check.** Send a synthetic request through two controlled services using the documented propagation mechanism. Compare the trace context at both services and repeat across a boundary where propagation is intentionally disabled.

**Evidence.** [OpenTelemetry commit-pinned documentation](https://github.com/open-telemetry/opentelemetry.io/blob/183b94bdc77ff12a9da51b7aeb58eac2492d555c/content/en/docs/concepts/context-propagation/index.md#propagation). Propagation carries context across supported boundaries, enabling signal correlation. Source mechanism inspected; target execution and README adoption remain unverified.
