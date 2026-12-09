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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Validate the dependency cases.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/object). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
