<!-- catalog
{
  "title": "Document reproducible regression search endpoints",
  "summary": "Record a demonstrably working and failing revision and the exact predicate.",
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
  "use_when": "A regression search requires known boundaries."
}
-->

# Document reproducible regression search endpoints

**Use when.** A regression search requires known boundaries.

**Problem.** An unknown starting state leads to misleading results.

**Practice.** Record a demonstrably working and failing revision and the exact predicate.

**Example (illustrative).** A test passes at release A and fails at release B.

**Limits.** Use a disposable checkout, known good and bad revisions and a deterministic bounded predicate. Distinguish untestable revisions from failures and restore the starting checkout after recording the result. The example is illustrative, not an executed result.

**Result to check.** In isolated checkouts, record both full commit IDs and run the same fixed test with identical relevant inputs at each. Require an actual passing and failing result before starting the search.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-bisect/2.50.0) — Description; bisect start. Bisection needs known endpoints bracketing the property under investigation. Mechanism inspected; README adoption and target execution remain unverified.
