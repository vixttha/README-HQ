<!-- catalog
{
  "title": "Differentiate invocation acceptance from execution success",
  "summary": "Explain the response boundary and where execution outcomes are observed.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "lambda-invocation",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A serverless function supports async invocation."
}
-->

# Differentiate invocation acceptance from execution success

**Use when.** A serverless function supports async invocation.

**Problem.** An acceptance status is mistaken for business success.

**Practice.** Explain the response boundary and where execution outcomes are observed.

**Example (illustrative).** An accepted event later produces a processing record.

**Limits.** Use the actual invocation type and a disposable function. API acceptance, function execution and downstream effect are separate; timeouts do not establish cancellation or rollback. The example is illustrative, not an executed result.

**Result to check.** Trace a test event to its final outcome.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
