<!-- catalog
{
  "title": "Document test setup failure scope",
  "summary": "Describe how the failure is reported and distinguish it from a tested assertion failure.",
  "tasks": [
    "verification",
    "quickstart"
  ],
  "tags": [
    "test-design",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A fixture setup fails before the test body runs."
}
-->

# Document test setup failure scope

**Use when.** A fixture setup fails before the test body runs.

**Problem.** A setup failure may be mislabeled as a product assertion failure or counted as executed coverage.

**Practice.** Describe how the failure is reported and distinguish it from a tested assertion failure.

**Example (illustrative).** A temporary service cannot start, so the dependent test never reaches its assertions.

**Limits.** Do not deliberately break shared or production dependencies. A setup error establishes an incomplete test outcome, not the correctness of the unexecuted assertion. The example is illustrative, not an executed result.

**Result to check.** Construct a synthetic fixture that raises during setup and a dependent test with a harmless sentinel assertion. Verify the report records a setup error, the sentinel is not reached, and unaffected independent cases are reported separately.

**Evidence.** [Pytest pinned source](https://github.com/pytest-dev/pytest/blob/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en/how-to/fixtures.rst). Fixture errors prevent dependent test bodies from executing and can affect multiple consumers. Source mechanism inspected; target execution and README adoption remain unverified.
