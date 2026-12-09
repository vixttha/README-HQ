<!-- catalog
{
  "title": "Document event retention age boundary",
  "summary": "State the configured age and retry limits.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "lambda-async",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Queued asynchronous events expire."
}
-->

# Document event retention age boundary

**Use when.** Queued asynchronous events expire.

**Problem.** Readers assume failed processing retries forever.

**Practice.** State the configured age and retry limits.

**Example (illustrative).** An old test event exceeds the configured retention window.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect configuration and failure metrics.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
