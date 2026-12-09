<!-- catalog
{
  "title": "Distinguish schema default annotation from automatic assignment",
  "summary": "Explain whether the application actually applies defaults.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "json-schema-annotations",
    "research-expansion",
    "expansion-v018"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A schema advertises default values."
}
-->

# Distinguish schema default annotation from automatic assignment

**Use when.** A schema advertises default values.

**Problem.** Clients expect a validator to populate missing data.

**Practice.** Explain whether the application actually applies defaults.

**Example (illustrative).** An omitted label remains omitted during plain validation.

**Limits.** Annotations such as defaults, examples and read-only labels are not automatic mutation or authorization rules. Verify the actual application's behavior separately from schema validation. The example is illustrative, not an executed result.

**Result to check.** Compare validated input with application output.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/annotations). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
