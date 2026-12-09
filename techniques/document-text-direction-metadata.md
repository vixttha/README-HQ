<!-- catalog
{
  "title": "Document text direction metadata",
  "summary": "Identify the actual direction mechanism and distinguish direction from language identity.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "internationalization",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A product displays text with different writing directions."
}
-->

# Document text direction metadata

**Use when.** A product displays text with different writing directions.

**Problem.** A string with the correct language tag can still render with incorrect punctuation or mixed-direction layout.

**Practice.** Identify the actual direction mechanism and distinguish direction from language identity.

**Example (illustrative).** An Arabic fixture uses appropriate direction metadata for its rendered content.

**Limits.** Do not infer a single direction for all content from a locale. Distinguish document defaults from per-string overrides and renderer support. The example is illustrative, not an executed result.

**Result to check.** Inspect the actual language and direction metadata for synthetic LTR and RTL strings; render each in the supported target and verify the intended base direction and punctuation placement.

**Evidence.** [Internationalization reference](https://www.w3.org/TR/string-meta/). Language metadata and base-direction metadata address related but distinct presentation requirements. Live reference inspected; target execution and README adoption remain unverified.
