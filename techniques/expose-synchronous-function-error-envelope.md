<!-- catalog
{
  "title": "Expose synchronous function error envelope",
  "summary": "Document how function failures appear in returned metadata or payload.",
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
  "use_when": "A synchronous invocation returns transport metadata and function output."
}
-->

# Expose synchronous function error envelope

**Use when.** A synchronous invocation returns transport metadata and function output.

**Problem.** Callers inspect only the transport status.

**Practice.** Document how function failures appear in returned metadata or payload.

**Example (illustrative).** Inspect FunctionError and the response body.

**Limits.** Use the actual invocation type and a disposable function. API acceptance, function execution and downstream effect are separate; timeouts do not establish cancellation or rollback. The example is illustrative, not an executed result.

**Result to check.** Invoke a harmless failing fixture and inspect both fields.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
