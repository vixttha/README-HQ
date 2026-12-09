<!-- catalog
{
  "title": "Explain mutually exclusive command option groups",
  "summary": "List mutually exclusive flags and required selection if applicable.",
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
  "use_when": "A CLI exposes incompatible choices.",
  "replacement": "explain-mutually-exclusive-command-options"
}
-->

# Explain mutually exclusive command option groups

**Retired duplicate.** Use the [canonical technique](explain-mutually-exclusive-command-options.md). This record retains its historical ID and evidence.

**Use when.** A CLI exposes incompatible choices.

**Problem.** Readers combine options that cannot coexist.

**Practice.** List mutually exclusive flags and required selection if applicable.

**Example (illustrative).** JSON output and plain output cannot be selected together.

**Limits.** Check the actual parser and Python version. Flag abbreviation, exclusivity and argument-file syntax can be configured; do not generalize the example to every CLI library. The example is illustrative, not an executed result.

**Result to check.** Run a conflicting fixture and inspect the error.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/argparse.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
