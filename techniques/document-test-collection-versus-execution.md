<!-- catalog
{
  "title": "Document test collection versus execution",
  "summary": "Distinguish collected cases from executed outcomes and show the supported collection inspection route.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "test-design",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A framework discovers tests before running them."
}
-->

# Document test collection versus execution

**Use when.** A framework discovers tests before running them.

**Problem.** A discovery count can be mistaken for a passing regression result.

**Practice.** Distinguish collected cases from executed outcomes and show the supported collection inspection route.

**Example (illustrative).** A collection report lists cases without claiming they passed.

**Limits.** Collection can import modules and execute collection hooks; it is not a sandbox. Neither collection success nor selected-case counts establish test execution. The example is illustrative, not an executed result.

**Result to check.** Run `pytest --collect-only -q` in a trusted disposable fixture, record node IDs, then run the selected cases and compare outcome counts against the collected list.

**Evidence.** [Pytest pinned source](https://github.com/pytest-dev/pytest/blob/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en/how-to/usage.rst). The collection-only invocation enumerates selected test identities without running their test bodies. Source mechanism inspected; target execution and README adoption remain unverified.
