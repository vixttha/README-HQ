<!-- catalog
{
  "title": "Explain reflog locality boundary",
  "summary": "State that local reference history is not a shared remote backup.",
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
  "use_when": "A repository exists on several machines."
}
-->

# Explain reflog locality boundary

**Use when.** A repository exists on several machines.

**Problem.** Users expect a fresh clone to recover another clone's local ref movements.

**Practice.** State that local reference history is not a shared remote backup.

**Example (illustrative).** One developer clone contains entries absent from a fresh clone.

**Limits.** Reflogs are repository-local and subject to expiration. Inspect objects without changing references first, and use an isolated recovery branch when needed; do not promise remote recovery of a missing local reflog. The example is illustrative, not an executed result.

**Result to check.** Compare reflogs in two disposable clones.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-reflog). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
