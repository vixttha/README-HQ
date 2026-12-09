<!-- catalog
{
  "title": "Explain multiline matching capability",
  "summary": "State whether matches can cross lines and what supported mode changes that behavior.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "cli-search",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "observed",
  "status": "active",
  "use_when": "A query may span line boundaries."
}
-->

# Explain multiline matching capability

**Use when.** A query may span line boundaries.

**Problem.** A pattern intended to cross a newline may fail under line-oriented search.

**Practice.** State whether matches can cross lines and what supported mode changes that behavior.

**Example (illustrative).** A fixture containing a two-line phrase is searched with and without multiline mode.

**Limits.** Allowing cross-line matches does not automatically change dot semantics or guarantee streaming memory usage. The example and proposed check are not target execution evidence.

**Result to check.** Create a two-line alpha/beta fixture and compare a regex containing an explicit newline with and without -U; record errors as well as matches.

**Evidence.** [Inspected pinned source documentation](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L1017). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** The multiline option permits matches to span lines. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [explain literal versus pattern matching](explain-literal-versus-pattern-matching.md). The match boundary is separate from whether a query is a literal or regex.
