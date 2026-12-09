<!-- catalog
{
  "title": "Document metric reset behavior",
  "summary": "Explain the reset condition and the supported interpretation across process lifetimes.",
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
  "use_when": "An accumulating metric can reset when its process restarts."
}
-->

# Document metric reset behavior

**Use when.** An accumulating metric can reset when its process restarts.

**Problem.** A process restart can reset a counter and produce nonsensical negative rates if the reset is ignored.

**Practice.** Explain the reset condition and the supported interpretation across process lifetimes.

**Example (illustrative).** A fixture counter restarts at its initial value after restarting the test process.

**Limits.** Do not subtract arbitrary first and last counter samples across resets or assume all resets are process restarts. The example is illustrative, not an executed result.

**Result to check.** Generate a synthetic counter sequence across a controlled fixture restart and inspect raw samples, the reset-aware query and the detected reset count. Compare with the documented expected behavior.

**Evidence.** [Prometheus commit-pinned documentation](https://github.com/prometheus/prometheus/blob/646552db48a98789cc54f85709b3fa9aebbf1631/docs/querying/functions.md#resets). Counter resets require reset-aware interpretation across process lifetimes. Source mechanism inspected; target execution and README adoption remain unverified.
