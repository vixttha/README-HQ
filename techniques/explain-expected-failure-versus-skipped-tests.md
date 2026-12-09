<!-- catalog
{
  "title": "Explain expected-failure versus skipped tests",
  "summary": "State why each relevant marker is used and distinguish expected failure, skip and unexpected success.",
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
  "use_when": "A suite marks known failures or inapplicable tests."
}
-->

# Explain expected-failure versus skipped tests

**Use when.** A suite marks known failures or inapplicable tests.

**Problem.** An expected failure or skipped case may be mistaken for a passing assertion.

**Practice.** State why each relevant marker is used and distinguish expected failure, skip and unexpected success.

**Example (illustrative).** A documented unsupported condition is skipped; a known failing case is marked separately.

**Limits.** Do not count skipped or expected-failure cases as demonstrated success. Explain whether strict unexpected passes fail the suite and why the marker is present. The example is illustrative, not an executed result.

**Result to check.** Create trusted synthetic skip, xfail and unexpected-pass cases; run `pytest -rxXs` and compare each category. Repeat with explicit strict xfail policy where relevant and record the exit result.

**Evidence.** [Pytest pinned source](https://github.com/pytest-dev/pytest/blob/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en/how-to/skipping.rst). Skip, expected failure and unexpected pass are separate reported outcomes; strict policy can change suite status. Source mechanism inspected; target execution and README adoption remain unverified.
