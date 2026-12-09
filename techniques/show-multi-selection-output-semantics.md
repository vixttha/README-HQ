<!-- catalog
{
  "title": "Show multi-selection output semantics",
  "summary": "Explain how selected values are emitted and which separator or output format is supported.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "shell-integration",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An interactive command permits selection of several items."
}
-->

# Show multi-selection output semantics

**Use when.** An interactive command permits selection of several items.

**Problem.** An interactive command permits selection of several items. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain how selected values are emitted and which separator or output format is supported.

**Example (illustrative).** Two selected fixture paths are emitted according to the documented output mode.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Select multiple items and inspect the downstream consumer's parsed input.

**Evidence.** [Primary research lead](https://github.com/junegunn/fzf/blob/master/README.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
