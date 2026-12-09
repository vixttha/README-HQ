<!-- catalog
{
  "title": "Distinguish event source polling from direct invocation",
  "summary": "Identify who polls and how batches reach the handler.",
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
  "use_when": "Functions receive records through event mappings."
}
-->

# Distinguish event source polling from direct invocation

**Use when.** Functions receive records through event mappings.

**Problem.** Readers configure producer invocation when a mapping is expected.

**Practice.** Identify who polls and how batches reach the handler.

**Example (illustrative).** A queue mapping delivers batches to the test handler.

**Limits.** Match the event source mapping type and enabled configuration. Polling, batch failure, offsets and retry semantics vary by source; do not replay or pause a production stream merely to test documentation. The example is illustrative, not an executed result.

**Result to check.** Inspect mapping configuration and test delivery.

**Evidence.** [Primary research lead](https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
