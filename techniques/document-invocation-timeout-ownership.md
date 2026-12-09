<!-- catalog
{
  "title": "Document invocation timeout ownership",
  "summary": "State timeout boundaries and avoid promising cancellation.",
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
  "use_when": "Client and function timeouts differ."
}
-->

# Document invocation timeout ownership

**Use when.** Client and function timeouts differ.

**Problem.** Readers interpret client disconnect as cancellation.

**Practice.** State timeout boundaries and avoid promising cancellation.

**Example (illustrative).** A client may stop waiting while the function finishes.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Observe a bounded test invocation with different deadlines.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
