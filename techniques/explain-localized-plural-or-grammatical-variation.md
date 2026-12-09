<!-- catalog
{
  "title": "Explain localized plural or grammatical variation",
  "summary": "Describe supported message variants and avoid constructing translations by concatenating fixed word fragments.",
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
  "use_when": "A project produces dynamic translated messages."
}
-->

# Explain localized plural or grammatical variation

**Use when.** A project produces dynamic translated messages.

**Problem.** A single translated plural template may produce incorrect grammar for other quantity categories.

**Practice.** Describe supported message variants and avoid constructing translations by concatenating fixed word fragments.

**Example (illustrative).** A message uses the locale's supported count-sensitive form.

**Limits.** Test the locale, time zone, direction and translation fallback actually supported. A single English or Gregorian example cannot establish correct behavior for all languages and calendars. The illustrative example is not an executed result.

**Result to check.** Inspect representative count values in a supported translated fixture.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
