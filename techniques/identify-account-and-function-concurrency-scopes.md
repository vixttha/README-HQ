<!-- catalog
{
  "title": "Identify account and function concurrency scopes",
  "summary": "Explain the account scope and the function reservation.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "lambda-concurrency",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Multiple functions share regional resources."
}
-->

# Identify account and function concurrency scopes

**Use when.** Multiple functions share regional resources.

**Problem.** Maintainers cannot interpret a single function limit.

**Practice.** Explain the account scope and the function reservation.

**Example (illustrative).** A test function reserves a small subset of regional capacity.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Review settings and relevant metrics.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
