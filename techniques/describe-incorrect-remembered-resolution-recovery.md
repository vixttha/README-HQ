<!-- catalog
{
  "title": "Describe incorrect remembered resolution recovery",
  "summary": "Document the supported route for discarding that remembered resolution and resolving afresh.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "git-rerere",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A previously recorded conflict resolution no longer applies."
}
-->

# Describe incorrect remembered resolution recovery

**Use when.** A previously recorded conflict resolution no longer applies.

**Problem.** Readers keep accepting an obsolete fix.

**Practice.** Document the supported route for discarding that remembered resolution and resolving afresh.

**Example (illustrative).** A changed fixture requires a different resolution.

**Limits.** Recorded resolutions are local unless explicitly transferred and reviewed. Inspect the resulting diff and staged state; a reused resolution may no longer fit changed context. The example is illustrative, not an executed result.

**Result to check.** In a disposable conflicted checkout, use the documented `git rerere forget -- path/to/file` route for the affected path, resolve it again, inspect the diff, and run the regression that the obsolete fix failed. Do not clear unrelated remembered resolutions.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-rerere/2.39.0) — Commands: forget. The manual defines a path-specific way to discard a resolution recorded for the current conflict. This supports the underlying mechanism, not an observed README adoption or executed target result; the technique remains unverified.
