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

**Problem.** A localized decimal or grouping separator may be misread as part of a machine-readable value.

**Practice.** Name the locale and distinguish displayed formatting from the machine-readable numeric representation.

**Example (illustrative).** A localized value uses a regional decimal separator while exported JSON retains its numeric form.

**Limits.** Formatting and parsing are distinct operations. Do not instruct readers to paste localized display strings into a machine-only field unless supported. The example is illustrative, not an executed result.

**Result to check.** Use the same synthetic numeric value with two supported formatting locales; compare rendered strings, then inspect the unchanged serialized numeric representation used by the interface.

**Evidence.** [Internationalization reference](https://www.w3.org/International/articles/intl/index.en.html). Locale-aware formatting applies presentation conventions to numeric values. Live reference inspected; target execution and README adoption remain unverified.
