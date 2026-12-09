<!-- catalog
{
  "title": "Show file-type filter inclusion and exclusion",
  "summary": "Explain the filter's mapping to file patterns and the difference between include and exclude selections.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "cli-search",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A search supports named file-type filters."
}
-->

# Show file-type filter inclusion and exclusion

**Use when.** A search supports named file-type filters.

**Problem.** A named file type can cover more extensions or globs than its everyday name implies.

**Practice.** Explain the filter's mapping to file patterns and the difference between include and exclude selections.

**Example (illustrative).** A Python-only search includes sample Python files while excluding JavaScript fixtures.

**Limits.** Type rules classify paths, not file content, and custom type definitions may alter the result. The example and proposed check are not target execution evidence.

**Result to check.** Use .py and .js fixtures containing the same marker; inspect --type-list and compare -tpy and -Tpy returned paths.

**Evidence.** [Inspected pinned source documentation](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L335-L378). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** The type flag selects a named glob set; type-not excludes a named set, and type-list exposes definitions. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [explain search exclusion precedence](explain-search-exclusion-precedence.md). Named type sets differ from ignore-rule priority.
