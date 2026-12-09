<!-- catalog
{
  "title": "Distinguish content language from formatting locale",
  "summary": "Name the separately configured language and locale when both affect examples.",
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
  "use_when": "A product can display one language with another regional formatting preference."
}
-->

# Distinguish content language from formatting locale

**Use when.** A product can display one language with another regional formatting preference.

**Problem.** Translated interface text does not guarantee that dates, numbers or currency follow the reader's formatting conventions.

**Practice.** Name the separately configured language and locale when both affect examples.

**Example (illustrative).** An English interface uses a selected regional date format.

**Limits.** Test the locale, time zone, direction and translation fallback actually supported. A single English or Gregorian example cannot establish correct behavior for all languages and calendars. The illustrative example is not an executed result.

**Result to check.** Inspect the actual settings and formatted fixture output.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
