<!-- catalog
{
  "title": "Document test configuration override location",
  "summary": "Name the effective configuration source and how the documented invocation selects a different one.",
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
  "use_when": "A test suite can use command-line and stored configuration."
}
-->

# Document test configuration override location

**Use when.** A test suite can use command-line and stored configuration.

**Problem.** A different working directory or configuration file can silently change test selection and behavior.

**Practice.** Name the effective configuration source and how the documented invocation selects a different one.

**Example (illustrative).** A dedicated integration configuration changes the test environment without altering the default file.

**Limits.** Do not assume rootdir changes sys.path or that all configuration files are merged. Record command-line options and environment overrides separately. The example is illustrative, not an executed result.

**Result to check.** Run a trusted fixture with its normal configuration and then with `pytest -c alternate.ini --collect-only`. Compare the reported rootdir, configfile and selected node IDs; inspect the actual settings changed.

**Evidence.** [Pytest pinned source](https://github.com/pytest-dev/pytest/blob/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en/reference/customize.rst). Pytest determines rootdir and configfile separately from import-path handling; an explicit configuration can change the effective settings. Source mechanism inspected; target execution and README adoption remain unverified.
