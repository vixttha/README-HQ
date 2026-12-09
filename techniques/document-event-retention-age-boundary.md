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

**Limits.** These distinctions apply to configured asynchronous invocation behavior, not every event source or synchronous request. Use synthetic events and a test destination; retention, retries and destination delivery must be checked independently. The example is illustrative, not an executed result.

**Result to check.** Inspect configuration and failure metrics.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
