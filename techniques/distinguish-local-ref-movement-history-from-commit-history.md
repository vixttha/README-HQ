<!-- catalog
{
  "title": "Distinguish local ref movement history from commit history",
  "summary": "Show where previous local ref values are recorded.",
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
  "use_when": "A repository has local reference logs."
}
-->

# Distinguish local ref movement history from commit history

**Use when.** A repository has local reference logs.

**Problem.** Readers assume a ref movement appears in the commit graph.

**Practice.** Show where previous local ref values are recorded.

**Example (illustrative).** A branch moved from one commit to another.

**Limits.** Reflogs are repository-local and subject to expiration. Inspect objects without changing references first, and use an isolated recovery branch when needed; do not promise remote recovery of a missing local reflog. The example is illustrative, not an executed result.

**Result to check.** Compare its reflog with ordinary history.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-reflog). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
