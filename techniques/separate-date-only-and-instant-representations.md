<!-- catalog
{
  "title": "Separate date-only and instant representations",
  "summary": "Explain whether a field is a calendar date or an instant with a time basis.",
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
  "use_when": "A product handles calendar dates and timestamped events."
}
-->

# Separate date-only and instant representations

**Use when.** A product handles calendar dates and timestamped events.

**Problem.** A calendar date without a time zone is not an instant; converting it as one can shift the intended date.

**Practice.** Explain whether a field is a calendar date or an instant with a time basis.

**Example (illustrative).** A due date has no time-of-day meaning while a recorded event has an explicit time basis.

**Limits.** Test the locale, time zone, direction and translation fallback actually supported. A single English or Gregorian example cannot establish correct behavior for all languages and calendars. The illustrative example is not an executed result.

**Result to check.** Inspect fixture parsing and rendering for both field types.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
