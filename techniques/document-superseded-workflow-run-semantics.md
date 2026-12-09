<!-- catalog
{
  "title": "Document superseded workflow run semantics",
  "summary": "Explain concurrency group behavior and which exact revision has a completed result.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ci"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "New commits can cancel or queue earlier CI runs."
}
-->

# Document superseded workflow run semantics

**Use when.** New commits can cancel or queue earlier CI runs.

**Problem.** New commits can cancel or queue earlier CI runs. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Explain concurrency group behavior and which exact revision has a completed result.

**Example (illustrative).** A canceled older check is not a failed current check or evidence of current success.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Review two superseding fixture runs and locate the current revision's outcome.

**Evidence.** Primary guidance: [concurrency documentation](https://docs.github.com/en/actions/concepts/workflows-and-actions/concurrency). This is a proposed README adaptation, not an independently observed reader outcome.
