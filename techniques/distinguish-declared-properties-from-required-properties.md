<!-- catalog
{
  "title": "Distinguish declared properties from required properties",
  "summary": "Show the required set separately from supported optional keys.",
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
  "use_when": "An object schema declares optional fields."
}
-->

# Distinguish declared properties from required properties

**Use when.** An object schema declares optional fields.

**Problem.** Readers assume every declared property is mandatory.

**Practice.** Show the required set separately from supported optional keys.

**Example (illustrative).** A name is required but description is optional.

**Limits.** Name the schema dialect and validator used by the project. Object constraints apply to instances, not automatically to application defaults, database writes or authorization; test valid and invalid synthetic objects. The example is illustrative, not an executed result.

**Result to check.** Validate fixtures with and without each field.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/object). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
