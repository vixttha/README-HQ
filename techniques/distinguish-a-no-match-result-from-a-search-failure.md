<!-- catalog
{
  "title": "Distinguish a no-match result from a search failure",
  "summary": "Document separate outcome meanings and stable stderr or status behavior where available.",
  "tasks": [
    "first-result",
    "verification"
  ],
  "tags": [
    "cli-search",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An automated search consumes exit status."
}
-->

# Distinguish a no-match result from a search failure

**Use when.** An automated search consumes exit status.

**Problem.** A script can incorrectly report an input error as a successful search with zero matches.

**Practice.** Document separate outcome meanings and stable stderr or status behavior where available.

**Example (illustrative).** An empty match set is not the same outcome as an unreadable input error.

**Limits.** Do not assume every command uses these codes; quiet mode can suppress the error outcome when a match is found. The example and proposed check are not target execution evidence.

**Result to check.** Use a known text fixture, absent pattern and nonexistent explicit input. Record stdout, stderr and exit status separately for each.

**Evidence.** [Inspected pinned source documentation](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/crates/core/flags/doc/template.rg.1#L126-L142). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** For an ordinary search the manual defines 0 for match, 1 for no match, 2 for error, with a quiet-mode exception when a match was found. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [explain search exclusion precedence](explain-search-exclusion-precedence.md). Result classification is different from which paths were eligible for search.
