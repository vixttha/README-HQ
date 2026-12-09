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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect a deliberately failed test event.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-retain-records.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
