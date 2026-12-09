<!-- catalog
{
  "title": "Document test collection versus execution",
  "summary": "Distinguish collected cases from executed outcomes and show the supported collection inspection route.",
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
  "use_when": "A framework discovers tests before running them."
}
-->

# Document test collection versus execution

**Use when.** A framework discovers tests before running them.

**Problem.** A suite that discovers tests successfully may still fail or never execute the intended cases.

**Practice.** Distinguish collected cases from executed outcomes and show the supported collection inspection route.

**Example (illustrative).** A collection report lists cases without claiming they passed.

**Limits.** Keep setup and teardown confined to test-owned resources. Report collected, executed, skipped and failed cases separately; a fixture passing does not establish behavior outside its configured scope. The illustrative example is not an executed result.

**Result to check.** Compare collected identifiers with a completed execution report.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
