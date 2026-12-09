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

**Problem.** Assembling a translated sentence from fixed word fragments can produce incorrect grammar or word order.

**Practice.** Describe supported message variants and avoid constructing translations by concatenating fixed word fragments.

**Example (illustrative).** A message uses the locale's supported count-sensitive form.

**Limits.** Do not assume every language has two plural forms or that an application implements MessageFormat 2. Verify the selected engine and locale data. The example is illustrative, not an executed result.

**Result to check.** Use synthetic messages with complete translatable patterns; test representative numeric categories for two supported locales using the actual formatter, including its fallback behavior.

**Evidence.** [Internationalization reference](https://www.unicode.org/reports/tr35/49/tr35-messageFormat.html). Message selection can use locale-specific plural rules and complete patterns rather than English-only suffix assumptions. Dated or edition-specific reference inspected; target execution and README adoption remain unverified.
