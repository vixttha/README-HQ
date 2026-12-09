<!-- catalog
{
  "title": "Document language fallback order",
  "summary": "Explain the actual fallback selection and how readers recognize untranslated content.",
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
  "use_when": "A requested translation may not exist."
}
-->

# Document language fallback order

**Use when.** A requested translation may not exist.

**Problem.** A missing translation can fall back to an unexpected language if the fallback order is not documented.

**Practice.** Explain the actual fallback selection and how readers recognize untranslated content.

**Example (illustrative).** A missing regional translation falls back to its supported base language when configured.

**Limits.** Test the locale, time zone, direction and translation fallback actually supported. A single English or Gregorian example cannot establish correct behavior for all languages and calendars. The illustrative example is not an executed result.

**Result to check.** Request a supported and unsupported locale and inspect the selected content.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
