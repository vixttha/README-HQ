<!-- catalog
{
  "title": "Document locale-sensitive number formatting",
  "summary": "Name the locale and distinguish displayed formatting from the machine-readable numeric representation.",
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
  "use_when": "An example contains numbers formatted differently by locale."
}
-->

# Document locale-sensitive number formatting

**Use when.** An example contains numbers formatted differently by locale.

**Problem.** The same digits and separators can represent different numbers in different locale conventions.

**Practice.** Name the locale and distinguish displayed formatting from the machine-readable numeric representation.

**Example (illustrative).** A localized value uses a regional decimal separator while exported JSON retains its numeric form.

**Limits.** Test the locale, time zone, direction and translation fallback actually supported. A single English or Gregorian example cannot establish correct behavior for all languages and calendars. The illustrative example is not an executed result.

**Result to check.** Compare display and exported fixture values.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
