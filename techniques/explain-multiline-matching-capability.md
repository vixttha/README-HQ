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

**Problem.** A query may span line boundaries. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** State whether matches can cross lines and what supported mode changes that behavior.

**Example (illustrative).** A fixture containing a two-line phrase is searched with and without multiline mode.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** The reader can reproduce which mode returns the intended match.

**Evidence.** [Primary research lead](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.

**Source reconciliation (2026-12-08).** [multiline flag summary](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L1017). The guide explicitly names the mode allowing cross-line matching. Observed in pinned source documentation; reader outcome not executed.
