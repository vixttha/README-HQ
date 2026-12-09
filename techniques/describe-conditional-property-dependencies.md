<!-- catalog
{
  "title": "Describe conditional property dependencies",
  "summary": "Explain required companion fields when a trigger property is present.",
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
  "use_when": "An object permits fields only in certain combinations."
}
-->

# Describe conditional property dependencies

**Use when.** An object permits fields only in certain combinations.

**Problem.** Readers treat each field as independent.

**Practice.** Explain required companion fields when a trigger property is present.

**Example (illustrative).** A delivery method requires its corresponding address.

**Limits.** Name the schema dialect and validator used by the project. Object constraints apply to instances, not automatically to application defaults, database writes or authorization; test valid and invalid synthetic objects. The example is illustrative, not an executed result.

**Result to check.** Validate the dependency cases.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/object). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
