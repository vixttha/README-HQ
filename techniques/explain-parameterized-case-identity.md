<!-- catalog
{
  "title": "Explain parameterized case identity",
  "summary": "Name meaningful parameter values and case identifiers so results can be mapped to tested behavior.",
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
  "use_when": "One test definition expands into several cases."
}
-->

# Explain parameterized case identity

**Use when.** One test definition expands into several cases.

**Problem.** A failing parameterized case can be hard to reproduce when the identifier is opaque.

**Practice.** Name meaningful parameter values and case identifiers so results can be mapped to tested behavior.

**Example (illustrative).** A parser test identifies separate empty, valid and malformed sample cases.

**Limits.** A generated ID may change with parameter ordering or configuration. Parameter values should not expose private data; a single selected case does not cover the parameter matrix. The example is illustrative, not an executed result.

**Result to check.** Declare two synthetic parameter sets with meaningful IDs, collect their node IDs, and execute one exact node ID. Compare the reported input, expected result and outcome without embedding secrets in identifiers.

**Evidence.** [Pytest pinned source](https://github.com/pytest-dev/pytest/blob/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en/how-to/parametrize.rst). Parametrization expands a definition into distinct input/expectation cases and can expose explicit case IDs. Source mechanism inspected; target execution and README adoption remain unverified.
