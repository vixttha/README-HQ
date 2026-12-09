<!-- catalog
{
  "title": "Label illustrative schema examples as nonexhaustive",
  "summary": "Distinguish examples from constraints and enumerated values.",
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
  "use_when": "A schema contains examples."
}
-->

# Label illustrative schema examples as nonexhaustive

**Use when.** A schema contains examples.

**Problem.** Readers infer the listed values are the only valid choices.

**Practice.** Distinguish examples from constraints and enumerated values.

**Example (illustrative).** A sample city is one of many valid strings.

**Limits.** Annotations such as defaults, examples and read-only labels are not automatic mutation or authorization rules. Verify the actual application's behavior separately from schema validation. The example is illustrative, not an executed result.

**Result to check.** Validate another allowed value.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/annotations). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
