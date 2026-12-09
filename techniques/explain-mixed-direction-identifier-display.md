<!-- catalog
{
  "title": "Explain mixed-direction identifier display",
  "summary": "Keep code and identifiers legible and distinguish their visual ordering from surrounding prose.",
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
  "use_when": "A localized document embeds identifiers from another writing direction."
}
-->

# Explain mixed-direction identifier display

**Use when.** A localized document embeds identifiers from another writing direction.

**Problem.** Identifiers embedded in right-to-left text can appear visually reordered without changing their logical value.

**Practice.** Keep code and identifiers legible and distinguish their visual ordering from surrounding prose.

**Example (illustrative).** A right-to-left example includes a separately isolated left-to-right file identifier.

**Limits.** Test the locale, time zone, direction and translation fallback actually supported. A single English or Gregorian example cannot establish correct behavior for all languages and calendars. The illustrative example is not an executed result.

**Result to check.** Inspect the identifier display in the supported renderer.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
