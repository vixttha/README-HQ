<!-- catalog
{
  "title": "Distinguish absent from default-valued scalar fields",
  "summary": "Name the field presence semantics and give both payload cases.",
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
  "use_when": "A serialized API needs to represent an omitted value separately from zero."
}
-->

# Distinguish absent from default-valued scalar fields

**Use when.** A serialized API needs to represent an omitted value separately from zero.

**Problem.** Consumers cannot tell whether a caller supplied a default-valued field.

**Practice.** Name the field presence semantics and give both payload cases.

**Example (illustrative).** A quantity of zero differs from an omitted quantity when presence is tracked.

**Limits.** Match the schema syntax, edition and language binding. Test serialized fixtures across supported versions; binary compatibility and JSON round trips can differ, and field numbers must not be casually reused. The example is illustrative, not an executed result.

**Result to check.** Round-trip the two cases through the target language binding.

**Evidence.** [Primary research lead](https://protobuf.dev/programming-guides/proto3/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
