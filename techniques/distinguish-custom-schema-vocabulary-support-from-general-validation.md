<!-- catalog
{
  "title": "Distinguish custom schema vocabulary support from general validation",
  "summary": "Identify the extension and validator that implements it.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "schema-dialect",
    "research-expansion",
    "expansion-v018"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A schema relies on custom keywords."
}
-->

# Distinguish custom schema vocabulary support from general validation

**Use when.** A schema relies on custom keywords.

**Problem.** A generic validator may not enforce the extension.

**Practice.** Identify the extension and validator that implements it.

**Example (illustrative).** A domain-specific constraint requires a custom vocabulary.

**Limits.** Name the supported schema dialect and validator extension set. A generic validator can accept a schema while failing to enforce custom semantics; use a fixture that isolates the extension. The example is illustrative, not an executed result.

**Result to check.** Verify a fixture that fails only that constraint.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/schema). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
