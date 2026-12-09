<!-- catalog
{
  "title": "Document unknown object property handling",
  "summary": "State the additional-property policy and illustrate rejection or acceptance.",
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
  "use_when": "An API accepts schema-validated objects."
}
-->

# Document unknown object property handling

**Use when.** An API accepts schema-validated objects.

**Problem.** Readers cannot predict whether extra keys are accepted.

**Practice.** State the additional-property policy and illustrate rejection or acceptance.

**Example (illustrative).** An extra debug key is rejected by a closed object schema.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Validate a fixture containing an unknown key.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/object). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
