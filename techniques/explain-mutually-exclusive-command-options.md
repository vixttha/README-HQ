<!-- catalog
{
  "title": "Explain mutually exclusive command options",
  "summary": "Group exclusive flags in the syntax explanation and give one valid concrete choice for each relevant mode.",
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
  "use_when": "A CLI exposes alternatives that cannot be used together."
}
-->

# Explain mutually exclusive command options

**Use when.** A CLI exposes alternatives that cannot be used together.

**Problem.** A reader can combine individually documented flags that the parser rejects together, or omit a choice that the parser requires.

**Practice.** Group exclusive flags in the syntax explanation; specify whether zero or exactly one must be chosen. Give a valid invocation for each mode and a conflicting invocation whose error can be recognized.

**Example (illustrative).** Select either JSON output or the interactive view, not both.

**Limits.** Apply only to actual mutually exclusive options. Optional and required groups differ; separate platform-specific command syntax from parser restrictions.

**Result to check.** Run each supported alternative, an invalid combination and (where relevant) the no-option case against a harmless fixture.

**Evidence.** [Primary research lead](https://developers.google.com/style/code-syntax). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.

**Source review (2026-12-08).** [Inspected reference](https://docs.python.org/3.12/library/argparse.html#mutual-exclusion). Python 3.12 argparse mutual-exclusion guidance supports the parser behavior; version-scoped, not an immutable source. No target execution is asserted.
