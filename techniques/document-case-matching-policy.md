<!-- catalog
{
  "title": "Document case-matching policy",
  "summary": "State the default and show how explicit case behavior affects a concrete query.",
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
  "use_when": "Search defaults or options change case sensitivity."
}
-->

# Document case-matching policy

**Use when.** Search defaults or options change case sensitivity.

**Problem.** A case-insensitive query may match identifiers that the reader intended to distinguish.

**Practice.** State the default and show how explicit case behavior affects a concrete query.

**Example (illustrative).** A mixed-case fixture demonstrates insensitive and sensitive searches.

**Limits.** Case behavior depends on the engine and effective flags; do not assume a shell alias or Unicode case handling is identical across tools. The example and proposed check are not target execution evidence.

**Result to check.** Use lines fast, FAST and Fast. Compare default, -i and -S searches with lowercase and uppercase patterns using a clean configuration.

**Evidence.** [Inspected pinned source documentation](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L998-L1004). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** The guide differentiates ignore-case from smart-case, which turns off case-insensitive behavior for a pattern containing uppercase letters. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [explain literal versus pattern matching](explain-literal-versus-pattern-matching.md). Case sensitivity is distinct from regex interpretation.
