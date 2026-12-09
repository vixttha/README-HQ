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
  "evidence": "observed",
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

**Source reconciliation (2026-12-08).** [ArgumentParser allow_abbrev](https://github.com/python/cpython/blob/4f2ab514693748456eb28ff1cfe2f8a4911093e4/Doc/library/argparse.rst#L110). The reference identifies abbreviation as configurable; use the target's full option names and test whether a shortened spelling is accepted. Observed in pinned source documentation; reader outcome not executed.
