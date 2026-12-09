<!-- catalog
{
  "title": "Distinguish environment assignment from command arguments",
  "summary": "Label which values are set in the environment, their scope and the command that reads them.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "code-presentation",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Configuration examples mix shell variables and CLI flags."
}
-->

# Distinguish environment assignment from command arguments

**Use when.** Configuration examples mix shell variables and CLI flags.

**Problem.** Configuration examples mix shell variables and CLI flags. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Label which values are set in the environment, their scope and the command that reads them.

**Example (illustrative).** Set an example mode variable for the process, then run the actual command.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** The process receives the intended value without treating it as a positional argument.

**Evidence.** [Primary research lead](https://developers.google.com/style/code-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
