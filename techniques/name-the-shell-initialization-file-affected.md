<!-- catalog
{
  "title": "Name the shell initialization file affected",
  "summary": "Identify the actual startup file and session scope; explain how to review the added lines.",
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
  "use_when": "Integration modifies shell startup configuration."
}
-->

# Name the shell initialization file affected

**Use when.** Integration modifies shell startup configuration.

**Problem.** Integration modifies shell startup configuration. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify the actual startup file and session scope; explain how to review the added lines.

**Example (illustrative).** A shell integration adds a documented line to the user's shell initialization file.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Inspect the disposable shell configuration before and after setup.

**Evidence.** [Primary research lead](https://github.com/junegunn/fzf/blob/master/README.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
