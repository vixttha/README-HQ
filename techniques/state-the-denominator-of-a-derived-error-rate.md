<!-- catalog
{
  "title": "State the denominator of a derived error rate",
  "summary": "Name the numerator, denominator, observation interval and exclusions so the rate has a clear meaning.",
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
  "use_when": "A dashboard computes a ratio from several metrics."
}
-->

# State the denominator of a derived error rate

**Use when.** A dashboard computes a ratio from several metrics.

**Problem.** A percentage can be misleading when readers cannot determine whether its denominator is requests, users, jobs or another population.

**Practice.** Name the numerator, denominator, observation interval and exclusions so the rate has a clear meaning.

**Example (illustrative).** Failed operations are divided by the defined total operation count.

**Limits.** Define whether the denominator is all attempts or a subset. Do not silently convert undefined ratios to zero or average per-instance ratios without justified weighting. The example is illustrative, not an executed result.

**Result to check.** Provide synthetic success and failure counts for a known observation interval. Calculate the declared ratio, then test the zero-traffic case and missing-series case using the actual dashboard expression.

**Evidence.** [Prometheus commit-pinned documentation](https://github.com/prometheus/prometheus/blob/646552db48a98789cc54f85709b3fa9aebbf1631/docs/querying/operators.md#arithmetic-binary-operators). A derived ratio depends on both operands and their matching series; missing or zero denominators require explicit handling. Source mechanism inspected; target execution and README adoption remain unverified.
