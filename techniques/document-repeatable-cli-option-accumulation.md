<!-- catalog
{
  "title": "Document repeatable CLI option accumulation",
  "summary": "Explain accumulation versus replacement behavior.",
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
  "use_when": "A parser supports flags supplied multiple times."
}
-->

# Document repeatable CLI option accumulation

**Use when.** A parser supports flags supplied multiple times.

**Problem.** Readers assume the final value replaces earlier ones.

**Practice.** Explain accumulation versus replacement behavior.

**Example (illustrative).** A repeated include flag builds a list of paths.

**Limits.** Check the actual parser and Python version. Flag abbreviation, exclusivity and argument-file syntax can be configured; do not generalize the example to every CLI library. The example is illustrative, not an executed result.

**Result to check.** Inspect parsed values for repeated options.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/argparse.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [append action](https://github.com/python/cpython/blob/4f2ab514693748456eb28ff1cfe2f8a4911093e4/Doc/library/argparse.rst#L795). The reference documents repeated arguments accumulating into a list, including interaction with defaults. Observed in pinned source documentation; reader outcome not executed.
