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

**Problem.** A suite generates inputs dynamically. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Record the generation configuration separately from the expected invariant or oracle.

**Example (illustrative).** A generated sequence is checked against a specified property rather than a fixed copied output.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the generated fixture and the actual assertion.

**Evidence.** [Primary research lead](https://docs.pytest.org/en/stable/how-to/fixtures.html). Proposed documentation adaptation, not an independently executed target check.
