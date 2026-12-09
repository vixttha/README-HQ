<!-- catalog
{
  "title": "Document cancellation versus confirmed selection",
  "summary": "Describe the result and status of cancellation separately from confirmation, especially for scripting.",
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
  "use_when": "An interactive action can be dismissed."
}
-->

# Document cancellation versus confirmed selection

**Use when.** An interactive action can be dismissed.

**Problem.** An interactive action can be dismissed. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Describe the result and status of cancellation separately from confirmation, especially for scripting.

**Example (illustrative).** Cancel returns no selected item; confirmation emits a selected value as documented.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Exercise both outcomes with a disposable candidate list.

**Evidence.** [Primary research lead](https://github.com/junegunn/fzf/blob/master/README.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
