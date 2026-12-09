<!-- catalog
{
  "title": "Document form value step alignment",
  "summary": "Show the allowed increment and applicable reference value.",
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
  "use_when": "An input constrains numeric increments."
}
-->

# Document form value step alignment

**Use when.** An input constrains numeric increments.

**Problem.** A value between minimum and maximum can fail validation when it does not align with the required step.

**Practice.** Show the allowed increment and applicable reference value.

**Example (illustrative).** A quantity accepts values in increments of two.

**Limits.** Test the actual browser and API separately. Browser constraint validation is a usability mechanism, not a security boundary; server validation must be enforced independently. The example is illustrative, not an executed result.

**Result to check.** Test aligned and misaligned values.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Constraint_validation). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
