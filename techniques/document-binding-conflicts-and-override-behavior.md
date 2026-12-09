<!-- catalog
{
  "title": "Document binding conflicts and override behavior",
  "summary": "List actual bindings and explain supported customization or disabling when they conflict.",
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
  "use_when": "A project adds shortcuts that may replace existing shortcuts."
}
-->

# Document binding conflicts and override behavior

**Use when.** A project adds shortcuts that may replace existing shortcuts.

**Problem.** A project adds shortcuts that may replace existing shortcuts. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** List actual bindings and explain supported customization or disabling when they conflict.

**Example (illustrative).** A user retains an existing shortcut by choosing the documented alternate binding.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Test the chosen binding in an isolated shell profile.

**Evidence.** [Primary research lead](https://github.com/junegunn/fzf/blob/master/README.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
