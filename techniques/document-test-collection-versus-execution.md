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

**Problem.** A framework discovers tests before running them. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Distinguish collected cases from executed outcomes and show the supported collection inspection route.

**Example (illustrative).** A collection report lists cases without claiming they passed.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare collected identifiers with a completed execution report.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
