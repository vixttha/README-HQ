<!-- catalog
{
  "title": "Document reservation of removed schema fields",
  "summary": "Record reserved field numbers and names and their purpose in the migration guide.",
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
  "use_when": "A serialized message drops a formerly used field."
}
-->

# Document reservation of removed schema fields

**Use when.** A serialized message drops a formerly used field.

**Problem.** A later contributor reuses its wire identity inadvertently.

**Practice.** Record reserved field numbers and names and their purpose in the migration guide.

**Example (illustrative).** A deleted field number remains reserved in the next schema.

**Limits.** Match the schema syntax, edition and language binding. Test serialized fixtures across supported versions; binary compatibility and JSON round trips can differ, and field numbers must not be casually reused. The example is illustrative, not an executed result.

**Result to check.** Compile the revised schema and inspect reserved declarations.

**Evidence.** [Primary research lead](https://protobuf.dev/programming-guides/proto3/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
