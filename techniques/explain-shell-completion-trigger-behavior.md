<!-- catalog
{
  "title": "Explain shell completion trigger behavior",
  "summary": "Name the trigger, the supported shell and the context in which it is recognized.",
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
  "use_when": "A CLI offers special completion triggers."
}
-->

# Explain shell completion trigger behavior

**Use when.** A CLI offers special completion triggers.

**Problem.** A CLI offers special completion triggers. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the trigger, the supported shell and the context in which it is recognized.

**Example (illustrative).** An interactive completion gesture differs from ordinary command execution.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Use the trigger in a supported shell and verify completion rather than execution.

**Evidence.** [Primary research lead](https://github.com/junegunn/fzf/blob/master/README.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
