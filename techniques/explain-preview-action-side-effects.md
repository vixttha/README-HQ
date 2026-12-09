<!-- catalog
{
  "title": "Explain preview action side effects",
  "summary": "Distinguish preview invocation from final action and describe safe preview behavior.",
  "tasks": [
    "quickstart",
    "demo"
  ],
  "tags": [
    "shell-integration",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An interactive UI invokes a preview command for selections."
}
-->

# Explain preview action side effects

**Use when.** An interactive UI invokes a preview command for selections.

**Problem.** An interactive UI invokes a preview command for selections. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Distinguish preview invocation from final action and describe safe preview behavior.

**Example (illustrative).** Moving the selection displays a fixture file but does not modify it.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Navigate a disposable selection and verify no unexpected writes.

**Evidence.** [Primary research lead](https://github.com/junegunn/fzf/blob/master/README.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
