<!-- catalog
{
  "title": "Document custom validity clearing behavior",
  "summary": "Explain when the application removes stale custom validity.",
  "tasks": [
    "handoff",
    "quickstart",
    "verification",
    "first-result"
  ],
  "tags": [
    "html-validation",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A form adds custom error messages."
}
-->

# Document custom validity clearing behavior

**Use when.** A form adds custom error messages.

**Problem.** A corrected field may remain invalid if the previous custom validity message is not cleared.

**Practice.** Explain when the application removes stale custom validity.

**Example (illustrative).** Correcting a field clears its custom error state.

**Limits.** Test the actual browser and API separately. Browser constraint validation is a usability mechanism, not a security boundary; server validation must be enforced independently. The example is illustrative, not an executed result.

**Result to check.** Enter invalid and corrected fixtures.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
