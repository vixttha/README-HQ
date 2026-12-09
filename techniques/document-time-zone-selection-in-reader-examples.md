<!-- catalog
{
  "title": "Document time-zone selection in reader examples",
  "summary": "State the actual selected zone and distinguish it from the stored instant or server configuration.",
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
  "use_when": "A displayed timestamp depends on a time-zone setting."
}
-->

# Document time-zone selection in reader examples

**Use when.** A displayed timestamp depends on a time-zone setting.

**Problem.** Readers may schedule the wrong instant if examples use local times without identifying their time zone.

**Practice.** State the actual selected zone and distinguish it from the stored instant or server configuration.

**Example (illustrative).** A fixture event is shown in the user's selected zone without changing its stored time.

**Limits.** Test the locale, time zone, direction and translation fallback actually supported. A single English or Gregorian example cannot establish correct behavior for all languages and calendars. The illustrative example is not an executed result.

**Result to check.** Compare the same fixture in two supported zones.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
