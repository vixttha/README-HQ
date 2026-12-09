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

**Result to check.** Use a disposable history with a known untestable midpoint. Inspect `git bisect log` for the skip and report the remaining suspect range if no unique culprit can be established; never mark an unrelated build failure as the target regression.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-bisect/2.50.0) — Bisect skip; Bisect run. An untestable revision can be skipped, including via exit status 125 in a scripted search; adjacent skipped commits can leave the culprit ambiguous. This supports the underlying mechanism, not an observed README adoption or executed target result; the technique remains unverified.
