<!-- catalog
{
  "title": "Separate object cardinality from field presence",
  "summary": "List count limits and required names independently.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "json-schema-object",
    "research-expansion",
    "expansion-v018"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A schema constrains the number of properties."
}
-->

# Separate object cardinality from field presence

**Use when.** A schema constrains the number of properties.

**Problem.** Readers mistake a property-count limit for named requirements.

**Practice.** List count limits and required names independently.

**Example (illustrative).** A metadata object permits up to ten entries.

**Limits.** Name the schema dialect and validator used by the project. Object constraints apply to instances, not automatically to application defaults, database writes or authorization; test valid and invalid synthetic objects. The example is illustrative, not an executed result.

**Result to check.** Validate a boundary-sized fixture.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/object). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
