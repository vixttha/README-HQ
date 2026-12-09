<!-- catalog
{
  "title": "Describe reflog expiration limitations",
  "summary": "Document applicable retention settings and avoid guarantees.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "git-reflog",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Local recovery records may expire."
}
-->

# Describe reflog expiration limitations

**Use when.** Local recovery records may expire.

**Problem.** Readers assume old commits remain recoverable forever.

**Practice.** Document applicable retention settings and avoid guarantees.

**Example (illustrative).** A historic entry may no longer be present after expiration.

**Limits.** Reflogs are repository-local and subject to expiration. Inspect objects without changing references first, and use an isolated recovery branch when needed; do not promise remote recovery of a missing local reflog. The example is illustrative, not an executed result.

**Result to check.** Inspect configured retention and available entries.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-reflog). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
