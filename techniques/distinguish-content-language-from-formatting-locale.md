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

**Problem.** A reader may assume translated labels also determine the number, date or currency format.

**Practice.** Name the separately configured language and locale when both affect examples.

**Example (illustrative).** An English interface uses a selected regional date format.

**Limits.** Do not claim that all products allow independent selection or that a language tag determines every regional preference. The example is illustrative, not an executed result.

**Result to check.** Use a synthetic configuration with separately selected content language and formatting locale. Verify the displayed translation and formatted number or date independently; record the effective settings.

**Evidence.** [Internationalization reference](https://www.w3.org/TR/2026/DNOTE-ltli-20261120/). The natural language of content and preferences for formatting and collation describe different aspects of internationalization. Dated or edition-specific reference inspected; target execution and README adoption remain unverified.
