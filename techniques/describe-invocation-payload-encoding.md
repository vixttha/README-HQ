<!-- catalog
{
  "title": "Describe invocation payload encoding",
  "summary": "Provide the accepted content encoding and minimal event structure.",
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
  "use_when": "A function receives serialized events."
}
-->

# Describe invocation payload encoding

**Use when.** A function receives serialized events.

**Problem.** Readers submit a payload in an incompatible shape.

**Practice.** Provide the accepted content encoding and minimal event structure.

**Example (illustrative).** A JSON object contains a request ID.

**Limits.** Use the actual invocation type and a disposable function. API acceptance, function execution and downstream effect are separate; timeouts do not establish cancellation or rollback. The example is illustrative, not an executed result.

**Result to check.** Validate the fixture before invoking a test function.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
