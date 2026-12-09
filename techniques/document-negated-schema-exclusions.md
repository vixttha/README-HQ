<!-- catalog
{
  "title": "Document negated schema exclusions",
  "summary": "Show the excluded instance and an accepted counterpart.",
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
  "use_when": "An input contract forbids a particular shape."
}
-->

# Document negated schema exclusions

**Use when.** An input contract forbids a particular shape.

**Problem.** Readers interpret an exclusion as an allowed variant.

**Practice.** Show the excluded instance and an accepted counterpart.

**Example (illustrative).** An empty object is explicitly forbidden.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Validate both objects.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/combining). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
