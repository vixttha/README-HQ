<!-- catalog
{
  "title": "Explain literal versus pattern matching",
  "summary": "Show when a query is literal versus a pattern and give the supported literal-mode route.",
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
  "use_when": "A search language interprets special characters."
}
-->

# Explain literal versus pattern matching

**Use when.** A search language interprets special characters.

**Problem.** A punctuation character in a search term can act as a regex metacharacter rather than its literal value.

**Practice.** Show when a query is literal versus a pattern and give the supported literal-mode route.

**Example (illustrative).** Search for a literal period rather than using it as a regular-expression wildcard.

**Limits.** Shell expansion is a separate interpretation layer; quote for the actual shell and avoid assuming literal mode changes case handling. The example and proposed check are not target execution evidence.

**Result to check.** Create lines a.b and axb; compare rg 'a.b' with rg -F 'a.b' using appropriate shell quoting.

**Evidence.** [Inspected pinned source documentation](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L1004-L1006). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** The fixed-strings option disables regex matching for the supplied pattern. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document case matching policy](document-case-matching-policy.md). Pattern grammar is independent of case policy.
