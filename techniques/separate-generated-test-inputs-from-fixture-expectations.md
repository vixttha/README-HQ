<!-- catalog
{
  "title": "Separate generated test inputs from fixture expectations",
  "summary": "Record the generation configuration separately from the expected invariant or oracle.",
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
  "use_when": "A suite generates inputs dynamically."
}
-->

# Separate generated test inputs from fixture expectations

**Use when.** A suite generates inputs dynamically.

**Problem.** Generated input files can change independently from expected outputs, masking a regression when both are regenerated together.

**Practice.** Record the generation configuration separately from the expected invariant or oracle.

**Example (illustrative).** A generated sequence is checked against a specified property rather than a fixed copied output.

**Limits.** Keep setup and teardown confined to test-owned resources. Report collected, executed, skipped and failed cases separately; a fixture passing does not establish behavior outside its configured scope. The illustrative example is not an executed result.

**Result to check.** Inspect the generated fixture and the actual assertion.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
