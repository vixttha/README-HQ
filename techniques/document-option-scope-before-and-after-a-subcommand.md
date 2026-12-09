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
  "evidence": "observed",
  "status": "active",
  "use_when": "A CLI interprets options differently at different command levels."
}
-->

# Document option scope before and after a subcommand

**Use when.** A CLI interprets options differently at different command levels.

**Problem.** An option accepted at the top level may be rejected by a subparser, or the same spelling may select a different setting in another command.

**Practice.** Place global and subcommand-specific options at their documented parser levels, show a complete invocation, and link the relevant help route for each level.

**Example (illustrative).** A global profile argument precedes the export subcommand; output format belongs to export.

**Limits.** Do not assume all parsers require global flags before the subcommand; some accept multiple placements or inherited options. Follow the actual parser and release.

**Result to check.** Run a harmless invocation at each supported level and confirm rejected placements produce the expected diagnostic.

**Evidence.** [Primary research lead](https://developers.google.com/style/code-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.

**Source review (2026-12-08).** [Inspected reference](https://docs.python.org/3.12/library/argparse.html#sub-commands). Python 3.12 subparser guidance supports parent and subcommand argument distinctions; inspect the target parser for actual placement. No target execution is asserted.

**Source reconciliation (2026-12-08).** [Subcommands](https://github.com/python/cpython/blob/4f2ab514693748456eb28ff1cfe2f8a4911093e4/Doc/library/argparse.rst#L1783). Separate parser definitions and invocation examples establish command-level option ownership; other parser implementations may allow different placements. Observed in pinned source documentation; reader outcome not executed.
