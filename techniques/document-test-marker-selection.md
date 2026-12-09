<!-- catalog
{
  "title": "Document test marker selection",
  "summary": "Name the actual marker expression used for a focused run and which categories remain outside it.",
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
  "use_when": "A suite groups tests by task or cost."
}
-->

# Document test marker selection

**Use when.** A suite groups tests by task or cost.

**Problem.** A focused marker run can be reported as the complete suite even though other cases were excluded.

**Practice.** Name the actual marker expression used for a focused run and which categories remain outside it.

**Example (illustrative).** A fast run selects unit tests while integration tests require another invocation.

**Limits.** A marker name is not proof of its cost or behavior. Distinguish a deselected case from a skipped or failed executed case. The example is illustrative, not an executed result.

**Result to check.** Inspect `pytest --markers`; compare collected node IDs for the full fixture and `pytest -m 'smoke and not slow' --collect-only -q`, then run the selected cases and retain deselection counts.

**Evidence.** [Pytest pinned source](https://github.com/pytest-dev/pytest/blob/26a3e489cd504a7302540d0fd929fa91c54b0b20/doc/en/how-to/mark.rst). Named marks label cases for selection; registered marks describe their purpose. Source mechanism inspected; target execution and README adoption remain unverified.
