<!-- catalog
{
  "title": "Explain consumer starting position for retained streams",
  "summary": "State the selected starting position and replay implications.",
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
  "use_when": "A new event mapping reads an existing stream."
}
-->

# Explain consumer starting position for retained streams

**Use when.** A new event mapping reads an existing stream.

**Problem.** Readers assume historical records are excluded.

**Practice.** State the selected starting position and replay implications.

**Example (illustrative).** A test consumer begins at the configured retained position.

**Limits.** Match the event source mapping type and enabled configuration. Polling, batch failure, offsets and retry semantics vary by source; do not replay or pause a production stream merely to test documentation. The example is illustrative, not an executed result.

**Result to check.** Check which fixture records are delivered first.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
