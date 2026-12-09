<!-- catalog
{
  "title": "Describe event batch failure granularity",
  "summary": "Explain supported partial failure reporting and duplicate handling.",
  "tasks": [
    "handoff",
    "verification"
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
  "use_when": "A handler receives multiple messages."
}
-->

# Describe event batch failure granularity

**Use when.** A handler receives multiple messages.

**Problem.** One failed item may cause successful items to be retried.

**Practice.** Explain supported partial failure reporting and duplicate handling.

**Example (illustrative).** One invalid fixture record is reported separately.

**Limits.** Match the event source mapping type and enabled configuration. Polling, batch failure, offsets and retry semantics vary by source; do not replay or pause a production stream merely to test documentation. The example is illustrative, not an executed result.

**Result to check.** Verify outcomes for a mixed test batch.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
