<!-- catalog
{
  "title": "Describe regression search restoration procedure",
  "summary": "Document the normal reset of the search session and protect uncommitted work.",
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
  "use_when": "A search checks out temporary revisions."
}
-->

# Describe regression search restoration procedure

**Use when.** A search checks out temporary revisions.

**Problem.** Contributors do not know how to return to their initial work state.

**Practice.** Document the normal reset of the search session and protect uncommitted work.

**Example (illustrative).** End a disposable bisect session after recording the result.

**Limits.** Use a disposable checkout, known good and bad revisions and a deterministic bounded predicate. Distinguish untestable revisions from failures and restore the starting checkout after recording the result. The example is illustrative, not an executed result.

**Result to check.** In an isolated clean checkout, record the initial branch or detached state and `git rev-parse HEAD`, save the bisect log outside the checkout, then run `git bisect reset` and compare the resulting branch, commit and status with the starting state.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-bisect/2.50.0) — Bisect reset. The default reset restores the revision selected before bisection began; an explicit reset argument can select another revision. This supports the underlying mechanism, not an observed README adoption or executed target result; the technique remains unverified.
