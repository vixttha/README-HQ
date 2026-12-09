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

**Problem.** Text rendered in the wrong direction can obscure the intended sequence of mixed-language content.

**Practice.** Identify the actual direction mechanism and distinguish direction from language identity.

**Example (illustrative).** An Arabic fixture uses appropriate direction metadata for its rendered content.

**Limits.** Test the locale, time zone, direction and translation fallback actually supported. A single English or Gregorian example cannot establish correct behavior for all languages and calendars. The illustrative example is not an executed result.

**Result to check.** Inspect the rendered direction and accessible text order.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
