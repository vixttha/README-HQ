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

**Problem.** A fixture can leave files, processes or database records behind when cleanup ownership is unclear.

**Practice.** Name the actual cleanup behavior and distinguish fixture resources from user-owned state.

**Example (illustrative).** A test fixture removes only its own temporary directory.

**Limits.** Keep setup and teardown confined to test-owned resources. Report collected, executed, skipped and failed cases separately; a fixture passing does not establish behavior outside its configured scope. The illustrative example is not an executed result.

**Result to check.** Observe resource cleanup after a successful and failing synthetic test.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
