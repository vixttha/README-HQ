<!-- catalog
{
  "title": "Document custom validity clearing behavior",
  "summary": "Explain when the application removes stale custom validity.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "html-validation",
    "research-expansion",
    "expansion-v019"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A form adds custom error messages."
}
-->

# Document custom validity clearing behavior

**Use when.** A form adds custom error messages.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Explain when the application removes stale custom validity.

**Example (illustrative).** Correcting a field clears its custom error state.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Enter invalid and corrected fixtures.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
