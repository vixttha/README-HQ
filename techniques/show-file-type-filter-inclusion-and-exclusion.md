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

**Problem.** A search supports named file-type filters. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain the filter's mapping to file patterns and the difference between include and exclude selections.

**Example (illustrative).** A Python-only search includes sample Python files while excluding JavaScript fixtures.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the returned paths against the controlled file set.

**Evidence.** [Primary research lead](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.

**Source reconciliation (2026-12-08).** [Manual filtering: file types](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L266). The guide explains file-type filtering in its dedicated section. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
