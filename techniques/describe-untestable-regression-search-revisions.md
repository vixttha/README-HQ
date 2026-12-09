<!-- catalog
{
  "title": "Describe untestable regression search revisions",
  "summary": "Explain how to record an untestable revision rather than invent a result.",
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
  "use_when": "Historic revisions cannot always be built."
}
-->

# Describe untestable regression search revisions

**Use when.** Historic revisions cannot always be built.

**Problem.** An unbuildable midpoint is misclassified as the regression.

**Practice.** Explain how to record an untestable revision rather than invent a result.

**Example (illustrative).** A historic dependency is no longer available.

**Limits.** Use a disposable checkout, known good and bad revisions and a deterministic bounded predicate. Distinguish untestable revisions from failures and restore the starting checkout after recording the result. The example is illustrative, not an executed result.

**Result to check.** Inspect the search record for skipped revisions.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-bisect). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
