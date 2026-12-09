<!-- catalog
{
  "title": "Show hidden-file inclusion explicitly",
  "summary": "Name the hidden-file behavior and the supported opt-in when the reader needs those files.",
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
  "use_when": "A search intentionally excludes hidden paths by default."
}
-->

# Show hidden-file inclusion explicitly

**Use when.** A search intentionally excludes hidden paths by default.

**Problem.** A search intentionally excludes hidden paths by default. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the hidden-file behavior and the supported opt-in when the reader needs those files.

**Example (illustrative).** A normal search omits a hidden fixture; the documented inclusion mode finds it.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Run both modes against the same synthetic directory.

**Evidence.** [Primary research lead](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.

**Source reconciliation (2026-12-08).** [automatic filtering](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L176-L201). The guide identifies hidden-file defaults and an opt-in flag. Observed in pinned source documentation; reader outcome not executed.
