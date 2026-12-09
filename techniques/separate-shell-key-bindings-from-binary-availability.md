<!-- catalog
{
  "title": "Separate shell key bindings from binary availability",
  "summary": "Distinguish executable discovery from interactive key binding installation and name the supported integration.",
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
  "use_when": "An installed CLI offers optional shell integrations."
}
-->

# Separate shell key bindings from binary availability

**Use when.** An installed CLI offers optional shell integrations.

**Problem.** An installed CLI offers optional shell integrations. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Distinguish executable discovery from interactive key binding installation and name the supported integration.

**Example (illustrative).** A direct CLI invocation works before the optional shell bindings are enabled.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Test binary help and a supported key binding separately.

**Evidence.** [Primary research lead](https://github.com/junegunn/fzf/blob/master/README.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
