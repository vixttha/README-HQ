<!-- catalog
{
  "title": "Explain metric label cardinality boundaries",
  "summary": "Name bounded label dimensions and identify unsupported high-cardinality identifiers.",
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
  "use_when": "A metric has labels whose value space affects resource usage."
}
-->

# Explain metric label cardinality boundaries

**Use when.** A metric has labels whose value space affects resource usage.

**Problem.** Unbounded label values such as request IDs can create excessive time-series counts and make metrics unusable.

**Practice.** Name bounded label dimensions and identify unsupported high-cardinality identifiers.

**Example (illustrative).** Use an operation category as a label rather than a unique request identifier.

**Limits.** Avoid unbounded identifiers and sensitive values as labels. A small fixture does not establish production memory or storage capacity. The example is illustrative, not an executed result.

**Result to check.** Create a bounded synthetic label matrix with known distinct value combinations. Count actual resulting series and compare with the documented allowed dimensions; test only a small fixture.

**Evidence.** [Prometheus commit-pinned documentation](https://github.com/prometheus/docs/blob/05422021747fe0809176829dd730cf35f01893fe/docs/practices/instrumentation.md#do-not-overuse-labels). Label combinations determine series cardinality and therefore resource usage. Source mechanism inspected; target execution and README adoption remain unverified.
