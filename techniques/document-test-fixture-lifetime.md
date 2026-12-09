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

**Problem.** A shared fixture can leak state between tests if readers assume it is recreated for every test.

**Practice.** Explain the actual fixture scope and whether state is recreated per test or shared over a wider run.

**Example (illustrative).** A temporary workspace is created for each case while a server fixture has wider scope.

**Limits.** Keep setup and teardown confined to test-owned resources. Report collected, executed, skipped and failed cases separately; a fixture passing does not establish behavior outside its configured scope. The illustrative example is not an executed result.

**Result to check.** Inspect setup and teardown events for a controlled test pair.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
