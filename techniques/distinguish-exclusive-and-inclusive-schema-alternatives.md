<!-- catalog
{
  "title": "Distinguish exclusive and inclusive schema alternatives",
  "summary": "Describe whether overlapping matches are permitted.",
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
  "use_when": "Input can match multiple schema branches."
}
-->

# Distinguish exclusive and inclusive schema alternatives

**Use when.** Input can match multiple schema branches.

**Problem.** Readers interpret anyOf and oneOf identically.

**Practice.** Describe whether overlapping matches are permitted.

**Example (illustrative).** A sample matching two branches fails an exclusive alternative.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Validate an overlapping fixture.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/combining). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
