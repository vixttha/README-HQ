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

**Problem.** An automated search consumes exit status. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Document separate outcome meanings and stable stderr or status behavior where available.

**Example (illustrative).** An empty match set is not the same outcome as an unreadable input error.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Run no-match and invalid-input fixtures and compare documented statuses.

**Evidence.** [Primary research lead](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
