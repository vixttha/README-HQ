<!-- catalog
{
  "title": "Distinguish failure destination from dead letter payload",
  "summary": "Describe which destination is configured and its record envelope.",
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
  "use_when": "Async invocation failures may be retained in different forms."
}
-->

# Distinguish failure destination from dead letter payload

**Use when.** Async invocation failures may be retained in different forms.

**Problem.** Responders expect identical diagnostic fields.

**Practice.** Describe which destination is configured and its record envelope.

**Example (illustrative).** A failure destination includes invocation outcome context.

**Limits.** These distinctions apply to configured asynchronous invocation behavior, not every event source or synchronous request. Use synthetic events and a test destination; retention, retries and destination delivery must be checked independently. The example is illustrative, not an executed result.

**Result to check.** Inspect a deliberately failed test event.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
