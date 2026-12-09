<!-- catalog
{
  "title": "Explain binary detection boundaries",
  "summary": "Describe the detection criterion or documented behavior and the supported binary search mode, if any.",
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
  "use_when": "A search tool treats binary content differently from text."
}
-->

# Explain binary detection boundaries

**Use when.** A search tool treats binary content differently from text.

**Problem.** A search tool treats binary content differently from text. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Describe the detection criterion or documented behavior and the supported binary search mode, if any.

**Example (illustrative).** A fixture containing a NUL byte is handled differently from a plain text fixture.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the documented result and exit behavior for both fixture types.

**Evidence.** [Primary research lead](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.

**Source reconciliation (2026-12-08).** [automatic filtering and binary data](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L176-L201). The guide identifies the NUL-byte heuristic and binary filtering; actual output varies with mode. Observed in pinned source documentation; reader outcome not executed.
