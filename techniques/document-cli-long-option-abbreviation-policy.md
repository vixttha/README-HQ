<!-- catalog
{
  "title": "Document CLI long option abbreviation policy",
  "summary": "State whether abbreviations are supported and prefer complete flags in examples.",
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
  "status": "active",
  "use_when": "A command parser accepts or rejects abbreviated flags."
}
-->

# Document CLI long option abbreviation policy

**Use when.** A command parser accepts or rejects abbreviated flags.

**Problem.** Readers rely on ambiguous shortened forms.

**Practice.** State whether abbreviations are supported and prefer complete flags in examples.

**Example (illustrative).** Use the full configuration option rather than a prefix.

**Limits.** Check the actual parser and Python version. Flag abbreviation, exclusivity and argument-file syntax can be configured; do not generalize the example to every CLI library. The example is illustrative, not an executed result.

**Result to check.** Test the documented abbreviation policy.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/argparse.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
