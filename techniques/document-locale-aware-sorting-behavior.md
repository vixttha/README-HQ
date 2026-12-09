<!-- catalog
{
  "title": "Document locale-aware sorting behavior",
  "summary": "State the actual sorting mode and avoid treating code-point ordering as universally alphabetical.",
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
  "use_when": "A list is sorted using language-sensitive rules."
}
-->

# Document locale-aware sorting behavior

**Use when.** A list is sorted using language-sensitive rules.

**Problem.** String sorting can differ across locales, so a fixed expected order may fail in another environment.

**Practice.** State the actual sorting mode and avoid treating code-point ordering as universally alphabetical.

**Example (illustrative).** A sample list is sorted according to the selected locale's configured behavior.

**Limits.** Test the locale, time zone, direction and translation fallback actually supported. A single English or Gregorian example cannot establish correct behavior for all languages and calendars. The illustrative example is not an executed result.

**Result to check.** Compare a controlled multilingual fixture under the documented sorting settings.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
