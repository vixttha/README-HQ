<!-- catalog
{
  "title": "Document test fixture lifetime",
  "summary": "Explain the actual fixture scope and whether state is recreated per test or shared over a wider run.",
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
  "use_when": "A test suite reuses setup across tests."
}
-->

# Document test fixture lifetime

**Use when.** A test suite reuses setup across tests.

**Problem.** Shared mutable state can make a focused test pass while a larger run fails.

**Practice.** Explain the actual fixture scope and whether state is recreated per test or shared over a wider run.

**Example (illustrative).** A temporary workspace is created for each case while a server fixture has wider scope.

**Limits.** Do not assume session scope guarantees a single instance across processes, workers or parameter sets. Avoid sharing mutable production state. The example is illustrative, not an executed result.

**Result to check.** Use two synthetic tests with a fixture creation counter and compare function versus module scope in disposable configurations. Record the observed setup/teardown counts for parameterized cases.

**Evidence.** [Pytest pinned source](https://github.com/pytest-dev/pytest/blob/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en/how-to/fixtures.rst). Fixture scope controls shared lifetime; parametrization can cause additional fixture instances. Source mechanism inspected; target execution and README adoption remain unverified.
