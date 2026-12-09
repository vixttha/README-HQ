<!-- catalog
{
  "title": "Document batch job completion freshness",
  "summary": "Explain whether the metric reflects last start, last successful completion or another event.",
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
  "use_when": "A scheduled job exposes an operational timestamp."
}
-->

# Document batch job completion freshness

**Use when.** A scheduled job exposes an operational timestamp.

**Problem.** A successful job from yesterday can appear healthy when its scheduled output is now stale.

**Practice.** Explain whether the metric reflects last start, last successful completion or another event.

**Example (illustrative).** A freshness panel uses the last successful completion timestamp.

**Limits.** Do not confuse start, completion and success. A recently failed run must not refresh a last-success indicator. The example is illustrative, not an executed result.

**Result to check.** In a disposable job fixture, record a known successful run followed by a controlled failed run. Compare the exposed last-success and completion timestamps and verify the reader's freshness calculation.

**Evidence.** [Prometheus commit-pinned documentation](https://github.com/prometheus/docs/blob/05422021747fe0809176829dd730cf35f01893fe/docs/practices/instrumentation.md#batch-jobs). The last successful batch run and the last completed run can represent separate timestamps. Source mechanism inspected; target execution and README adoption remain unverified.
