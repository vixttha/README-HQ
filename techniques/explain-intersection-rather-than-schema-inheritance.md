<!-- catalog
{
  "title": "Explain intersection rather than schema inheritance",
  "summary": "Show that all applicable constraints must pass.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "json-schema-composition",
    "research-expansion",
    "expansion-v018"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A schema combines independently applicable constraints."
}
-->

# Explain intersection rather than schema inheritance

**Use when.** A schema combines independently applicable constraints.

**Problem.** Readers assume combining schemas overrides earlier rules.

**Practice.** Show that all applicable constraints must pass.

**Example (illustrative).** An identifier must satisfy both length and pattern constraints.

**Limits.** Use the intended dialect and validator with fixtures matching zero, one and multiple applicable branches. Composition applies constraints and is not ordinary inheritance or override behavior. The example is illustrative, not an executed result.

**Result to check.** Validate a fixture violating only one constraint.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/combining). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
