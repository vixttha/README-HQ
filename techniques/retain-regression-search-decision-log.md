<!-- catalog
{
  "title": "Retain regression search decision log",
  "summary": "Preserve the search decisions alongside the result.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "git-bisect",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A maintainer narrows a bug to a commit range."
}
-->

# Retain regression search decision log

**Use when.** A maintainer narrows a bug to a commit range.

**Problem.** The conclusion cannot be reconstructed from the final revision alone.

**Practice.** Preserve the search decisions alongside the result.

**Example (illustrative).** A bisect log records the known states and chosen midpoints.

**Limits.** Use a disposable checkout, known good and bad revisions and a deterministic bounded predicate. Distinguish untestable revisions from failures and restore the starting checkout after recording the result. The example is illustrative, not an executed result.

**Result to check.** Replay the recorded decisions in a disposable clone.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-bisect). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
