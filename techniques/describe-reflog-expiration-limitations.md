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

**Result to check.** Inspect `git config --get-regexp '^gc\..*reflogexpire'` and `git reflog show HEAD`; account for absent overrides and ref-specific settings. Report entries actually present rather than promising recovery until a stated date.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-reflog/2.50.0) — Options for expire. The default general expiration is 90 days; unreachable entries are eligible for earlier expiration after 30 days. Both policies may be overridden. This supports the underlying mechanism, not an observed README adoption or executed target result; the technique remains unverified.
