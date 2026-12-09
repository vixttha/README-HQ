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

**Problem.** A search language interprets special characters. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Show when a query is literal versus a pattern and give the supported literal-mode route.

**Example (illustrative).** Search for a literal period rather than using it as a regular-expression wildcard.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** A controlled fixture distinguishes the two modes.

**Evidence.** [Primary research lead](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.

**Source reconciliation (2026-12-08).** [fixed-strings flag summary](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L1004). The guide explicitly distinguishes literal matching from regular-expression matching. Observed in pinned source documentation; reader outcome not executed.
