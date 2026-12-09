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

**Limits.** Do not interpret all links as synchronous nesting or infer wall-clock ordering solely from parentage. The example is illustrative, not an executed result.

**Result to check.** Produce a nested synthetic operation and a separate asynchronous linked operation. Inspect parent IDs and link metadata in the exported traces and compare the graph against the documented relationship.

**Evidence.** [OpenTelemetry commit-pinned documentation](https://github.com/open-telemetry/opentelemetry.io/blob/183b94bdc77ff12a9da51b7aeb58eac2492d555c/content/en/docs/concepts/signals/traces.md#span-links). Parent relationships and span links can represent distinct relationships between operations. Source mechanism inspected; target execution and README adoption remain unverified.
