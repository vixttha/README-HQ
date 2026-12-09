<!-- catalog
{
  "title": "Publish event mapping pause behavior",
  "summary": "Describe what stopping consumption changes and what remains.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "lambda-event-sources",
    "research-expansion",
    "expansion-v017",
    "aws",
    "cloud"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Operators disable a mapping."
}
-->

# Publish event mapping pause behavior

**Use when.** Operators disable a mapping.

**Problem.** Readers assume disabling deletes its source.

**Practice.** Describe what stopping consumption changes and what remains.

**Example (illustrative).** A paused mapping leaves its queue intact.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Check mapping state and retained test records.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
