<!-- catalog
{
  "title": "Document stable wire field number identity",
  "summary": "Explain why the existing wire number is part of the compatibility contract.",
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
  "use_when": "A Protocol Buffers schema evolves across releases."
}
-->

# Document stable wire field number identity

**Use when.** A Protocol Buffers schema evolves across releases.

**Problem.** Contributors renumber fields based on cosmetic ordering.

**Practice.** Explain why the existing wire number is part of the compatibility contract.

**Example (illustrative).** A renamed title field keeps its original wire number.

**Limits.** Match the schema syntax, edition and language binding. Test serialized fixtures across supported versions; binary compatibility and JSON round trips can differ, and field numbers must not be casually reused. The example is illustrative, not an executed result.

**Result to check.** Compare old and new schema field numbers and round-trip a fixture.

**Evidence.** [Primary research lead](https://protobuf.dev/programming-guides/proto3/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
