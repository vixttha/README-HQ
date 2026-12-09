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

**Problem.** A suite marks known failures or inapplicable tests. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State why each relevant marker is used and distinguish expected failure, skip and unexpected success.

**Example (illustrative).** A documented unsupported condition is skipped; a known failing case is marked separately.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect actual result categories and their recorded reasons.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
