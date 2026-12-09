<!-- catalog
{
  "title": "Distinguish a shell plugin from its underlying tool",
  "summary": "Name the independent project and compatibility boundary, and point readers to its own installation route.",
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
  "use_when": "An editor or shell wrapper is released separately from a CLI."
}
-->

# Distinguish a shell plugin from its underlying tool

**Use when.** An editor or shell wrapper is released separately from a CLI.

**Problem.** An editor or shell wrapper is released separately from a CLI. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the independent project and compatibility boundary, and point readers to its own installation route.

**Example (illustrative).** A shell integration plugin depends on the binary but has its own version.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Verify both installed versions against the stated support route.

**Evidence.** [Primary research lead](https://github.com/junegunn/fzf/blob/master/README.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
