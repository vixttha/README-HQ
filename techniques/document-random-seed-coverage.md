<!-- catalog
{
  "title": "Document random seed coverage",
  "summary": "Name which generators are initialized and distinguish those from uncontrolled sources of randomness.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ml-reproducibility",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A numerical example uses several random number generators."
}
-->

# Document random seed coverage

**Use when.** A numerical example uses several random number generators.

**Problem.** A numerical example uses several random number generators. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name which generators are initialized and distinguish those from uncontrolled sources of randomness.

**Example (illustrative).** A fixture records its framework and preprocessing seeds separately.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the recorded generator configuration and rerun the fixture.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
