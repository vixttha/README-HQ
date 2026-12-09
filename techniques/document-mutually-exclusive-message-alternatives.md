<!-- catalog
{
  "title": "Document mutually exclusive message alternatives",
  "summary": "Show each valid alternative and describe the actual replacement or selection behavior.",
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
  "use_when": "A message uses a oneof group."
}
-->

# Document mutually exclusive message alternatives

**Use when.** A message uses a oneof group.

**Problem.** Readers supply incompatible alternatives together without understanding selection.

**Practice.** Show each valid alternative and describe the actual replacement or selection behavior.

**Example (illustrative).** A notification targets either a user or a group.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Serialize separate valid examples and inspect the active alternative.

**Evidence.** [Primary research lead](https://protobuf.dev/programming-guides/proto3/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
