<!-- catalog
{
  "title": "Distinguish current-session and future-session activation",
  "summary": "Explain whether the supported setup requires sourcing a file, opening a new shell or neither.",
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
  "use_when": "Shell configuration changes take effect at different times."
}
-->

# Distinguish current-session and future-session activation

**Use when.** Shell configuration changes take effect at different times.

**Problem.** Shell configuration changes take effect at different times. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Explain whether the supported setup requires sourcing a file, opening a new shell or neither.

**Example (illustrative).** A new terminal session loads the configured integration.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Compare behavior in the current session and a fresh session.

**Evidence.** [Primary research lead](https://github.com/junegunn/fzf/blob/master/README.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
