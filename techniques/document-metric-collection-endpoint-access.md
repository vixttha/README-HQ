<!-- catalog
{
  "title": "Document metric collection endpoint access",
  "summary": "Identify its actual address scope, intended collector and access requirements without encouraging public exposure.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "metrics",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A metrics endpoint exposes operational data."
}
-->

# Document metric collection endpoint access

**Use when.** A metrics endpoint exposes operational data.

**Problem.** A metrics endpoint may be reachable only from a collector or authenticated context, making a public-browser example fail.

**Practice.** Identify its actual address scope, intended collector and access requirements without encouraging public exposure.

**Example (illustrative).** A fixture collector reads a locally accessible metrics endpoint.

**Limits.** Match the metric type, units, aggregation period and actual instrumentation. A missing series, reset or sampled observation must not be treated as an unconditional measured zero. The illustrative example is not an executed result.

**Result to check.** Verify access from the intended test collector and inspect the returned metric names.

**Evidence.** [Primary research lead](https://prometheus.io/docs/practices/instrumentation/). Proposed documentation adaptation, not an independently executed target check.
