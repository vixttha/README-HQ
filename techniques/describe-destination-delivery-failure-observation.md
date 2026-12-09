<!-- catalog
{
  "title": "Describe destination delivery failure observation",
  "summary": "Identify delivery failure signals and investigation route.",
  "tasks": [
    "handoff",
    "verification"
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
  "use_when": "A function outcome is forwarded elsewhere."
}
-->

# Describe destination delivery failure observation

**Use when.** A function outcome is forwarded elsewhere.

**Problem.** Readers assume outcome retention always succeeds.

**Practice.** Identify delivery failure signals and investigation route.

**Example (illustrative).** An invalid test destination produces a delivery failure metric.

**Limits.** These distinctions apply to configured asynchronous invocation behavior, not every event source or synchronous request. Use synthetic events and a test destination; retention, retries and destination delivery must be checked independently. The example is illustrative, not an executed result.

**Result to check.** Review a controlled failure observation.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
