<!-- catalog
{
  "title": "Explain pattern based object keys",
  "summary": "Show accepted key patterns and representative counterexamples.",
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
  "use_when": "A schema allows dynamically named properties."
}
-->

# Explain pattern based object keys

**Use when.** A schema allows dynamically named properties.

**Problem.** Readers expect only enumerated keys.

**Practice.** Show accepted key patterns and representative counterexamples.

**Example (illustrative).** Metrics keys begin with a designated prefix.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Validate matching and nonmatching keys.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/object). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
