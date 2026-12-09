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

**Problem.** A skipped test provides no executed outcome, whereas an expected failure exercises a known defect under specified conditions.

**Practice.** State why each relevant marker is used and distinguish expected failure, skip and unexpected success.

**Example (illustrative).** A documented unsupported condition is skipped; a known failing case is marked separately.

**Limits.** Keep setup and teardown confined to test-owned resources. Report collected, executed, skipped and failed cases separately; a fixture passing does not establish behavior outside its configured scope. The illustrative example is not an executed result.

**Result to check.** Inspect actual result categories and their recorded reasons.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
