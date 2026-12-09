<!-- catalog
{
  "title": "Publish automated regression search exit contract",
  "summary": "State how the script distinguishes pass, fail and skip.",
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
  "use_when": "A search tool executes a test script."
}
-->

# Publish automated regression search exit contract

**Use when.** A search tool executes a test script.

**Problem.** Unrelated command failures may be classified as product failures.

**Practice.** State how the script distinguishes pass, fail and skip.

**Example (illustrative).** A test script uses the documented bisect exit values.

**Limits.** Use a disposable checkout, known good and bad revisions and a deterministic bounded predicate. Distinguish untestable revisions from failures and restore the starting checkout after recording the result. The example is illustrative, not an executed result.

**Result to check.** Exercise a fixture wrapper with explicit 0 (good), 1 (bad), 125 (skip), and 128 (abort) cases. Guard missing commands and infrastructure failures rather than treating 126 or 127 as proof of a product regression.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-bisect/2.50.0) — Bisect run. The script result distinguishes good, bad, skipped and aborting outcomes. Mechanism inspected; README adoption and target execution remain unverified.
