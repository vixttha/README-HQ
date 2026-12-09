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

**Problem.** A parameterized failure may be impossible to reproduce if the parameter identity and invocation are omitted.

**Practice.** Name meaningful parameter values and case identifiers so results can be mapped to tested behavior.

**Example (illustrative).** A parser test identifies separate empty, valid and malformed sample cases.

**Limits.** Keep setup and teardown confined to test-owned resources. Report collected, executed, skipped and failed cases separately; a fixture passing does not establish behavior outside its configured scope. The illustrative example is not an executed result.

**Result to check.** Compare reported test IDs with the actual parameter set.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
