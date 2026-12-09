<!-- catalog
{
  "title": "Document option scope before and after a subcommand",
  "summary": "Place global options and subcommand options in their correct positions and name their scope.",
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
  "use_when": "A CLI interprets options differently at different command levels."
}
-->

# Document option scope before and after a subcommand

**Use when.** A CLI interprets options differently at different command levels.

**Problem.** A CLI interprets options differently at different command levels. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Place global options and subcommand options in their correct positions and name their scope.

**Example (illustrative).** A global profile argument precedes the export subcommand; output format belongs to export.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** A sample parses the intended option at the intended scope.

**Evidence.** [Primary research lead](https://developers.google.com/style/code-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.

**Source review (2026-12-08).** [Inspected reference](https://docs.python.org/3.12/library/argparse.html#sub-commands). Python 3.12 subparser guidance supports parent and subcommand argument distinctions; inspect the target parser for actual placement. No target execution is asserted.
