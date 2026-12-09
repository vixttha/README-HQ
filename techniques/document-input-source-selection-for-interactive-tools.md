<!-- catalog
{
  "title": "Document input-source selection for interactive tools",
  "summary": "Identify default source and explicit standard-input mode; describe the context that switches them.",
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
  "use_when": "An interactive picker consumes different input sources depending on invocation."
}
-->

# Document input-source selection for interactive tools

**Use when.** An interactive picker consumes different input sources depending on invocation.

**Problem.** An interactive picker consumes different input sources depending on invocation. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify default source and explicit standard-input mode; describe the context that switches them.

**Example (illustrative).** A piped list becomes the candidate set instead of a filesystem scan.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Feed a synthetic list and inspect the displayed choices.

**Evidence.** [Primary research lead](https://github.com/junegunn/fzf/blob/master/README.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
