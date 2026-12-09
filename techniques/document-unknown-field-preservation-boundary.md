<!-- catalog
{
  "title": "Document unknown field preservation boundary",
  "summary": "State which supported transformations preserve unknown fields and which have not been established.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "protobuf-schema",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Different schema revisions exchange binary messages."
}
-->

# Document unknown field preservation boundary

**Use when.** Different schema revisions exchange binary messages.

**Problem.** An intermediate conversion may discard information from newer senders.

**Practice.** State which supported transformations preserve unknown fields and which have not been established.

**Example (illustrative).** An older binary reader forwards a fixture from a newer schema; JSON conversion is separately checked.

**Limits.** Match the schema syntax, edition and language binding. Test serialized fixtures across supported versions; binary compatibility and JSON round trips can differ, and field numbers must not be casually reused. The example is illustrative, not an executed result.

**Result to check.** Round-trip the newer fixture through each supported transformation.

**Evidence.** [Primary research lead](https://protobuf.dev/programming-guides/proto3/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
