<!-- catalog
{
  "title": "Describe fixture teardown responsibility",
  "summary": "Name the actual cleanup behavior and distinguish fixture resources from user-owned state.",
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
  "use_when": "A test allocates resources that must be released."
}
-->

# Describe fixture teardown responsibility

**Use when.** A test allocates resources that must be released.

**Problem.** A test allocates resources that must be released. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the actual cleanup behavior and distinguish fixture resources from user-owned state.

**Example (illustrative).** A test fixture removes only its own temporary directory.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Observe resource cleanup after a successful and failing synthetic test.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
