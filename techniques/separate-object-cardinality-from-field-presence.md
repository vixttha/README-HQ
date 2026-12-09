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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Validate a boundary-sized fixture.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/object). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
