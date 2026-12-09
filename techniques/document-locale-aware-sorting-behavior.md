<!-- catalog
{
  "title": "Document locale-aware sorting behavior",
  "summary": "State the actual sorting mode and avoid treating code-point ordering as universally alphabetical.",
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
  "use_when": "A list is sorted using language-sensitive rules."
}
-->

# Document locale-aware sorting behavior

**Use when.** A list is sorted using language-sensitive rules.

**Problem.** A reader can interpret a locale-specific list order as a missing record or inconsistent search result.

**Practice.** State the actual sorting mode and avoid treating code-point ordering as universally alphabetical.

**Example (illustrative).** A sample list is sorted according to the selected locale's configured behavior.

**Limits.** Do not assert one universal alphabetical order. Locale data, comparator options and library versions may affect ordering. The example is illustrative, not an executed result.

**Result to check.** Sort the same small multilingual synthetic list using the documented comparator and two supported locales; compare the returned order and test tie handling with the stated options.

**Evidence.** [Internationalization reference](https://www.w3.org/International/articles/intl/index.en.html). Locale-aware collation can order the same strings differently from binary code-point comparison. Live reference inspected; target execution and README adoption remain unverified.
