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

**Problem.** One test definition expands into several cases. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name meaningful parameter values and case identifiers so results can be mapped to tested behavior.

**Example (illustrative).** A parser test identifies separate empty, valid and malformed sample cases.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare reported test IDs with the actual parameter set.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
