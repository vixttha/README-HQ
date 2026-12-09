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

**Result to check.** In a disposable checkout, compare `git reflog show HEAD` and `git log --oneline HEAD` after switching between existing branches. Identify a checkout movement from the first output and distinguish it from commits in the second.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-reflog/2.50.0) — Description: show. Reflog entries describe changes to reference tips in the local repository rather than ancestry alone. This supports the underlying mechanism, not an observed README adoption or executed target result; the technique remains unverified.
