<!-- catalog
{
  "title": "Explain CLI argument file expansion",
  "summary": "Specify the configured prefix and argument file parsing rules.",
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
  "use_when": "A parser reads arguments from a file."
}
-->

# Explain CLI argument file expansion

**Use when.** A parser reads arguments from a file.

**Problem.** Readers assume file content is always shell syntax.

**Practice.** Specify the configured prefix and argument file parsing rules.

**Example (illustrative).** An argument list file supplies test options.

**Limits.** Check the actual parser and Python version. Flag abbreviation, exclusivity and argument-file syntax can be configured; do not generalize the example to every CLI library. The example is illustrative, not an executed result.

**Result to check.** Compare parsed values with the direct invocation.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/argparse.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [fromfile_prefix_chars](https://github.com/python/cpython/blob/4f2ab514693748456eb28ff1cfe2f8a4911093e4/Doc/library/argparse.rst#L99). Argument-file loading is explicitly configurable, not a universal shell expansion rule. Observed in pinned source documentation; reader outcome not executed.
