<!-- catalog
{
  "title": "Distinguish subcommand option ownership",
  "summary": "Show where each option belongs in the invocation.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "python-argparse",
    "research-expansion",
    "expansion-v0110",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "retired",
  "use_when": "A CLI exposes global and subcommand-specific arguments.",
  "replacement": "document-option-scope-before-and-after-a-subcommand"
}
-->

# Distinguish subcommand option ownership

**Retired duplicate.** Use the [canonical technique](document-option-scope-before-and-after-a-subcommand.md). This record retains its historical ID and evidence.

**Use when.** A CLI exposes global and subcommand-specific arguments.

**Problem.** Users place flags at an unsupported parser level.

**Practice.** Show where each option belongs in the invocation.

**Example (illustrative).** A global verbosity flag precedes the subcommand.

**Limits.** Check the actual parser and Python version. Flag abbreviation, exclusivity and argument-file syntax can be configured; do not generalize the example to every CLI library. The example is illustrative, not an executed result.

**Result to check.** Test accepted and rejected placements.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/argparse.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
