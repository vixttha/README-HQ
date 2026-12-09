<!-- catalog
{
  "title": "Distinguish localized UI labels from stable configuration keys",
  "summary": "Name the stable machine-facing key separately from its actual localized label.",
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
  "use_when": "A reader changes settings through translated controls."
}
-->

# Distinguish localized UI labels from stable configuration keys

**Use when.** A reader changes settings through translated controls.

**Problem.** A localized display label can change without changing the stable configuration key used in scripts.

**Practice.** Name the stable machine-facing key separately from its actual localized label.

**Example (illustrative).** A translated display name maps to one unchanged configuration identifier.

**Limits.** Test the locale, time zone, direction and translation fallback actually supported. A single English or Gregorian example cannot establish correct behavior for all languages and calendars. The illustrative example is not an executed result.

**Result to check.** Inspect the configuration before and after selecting the localized control.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
