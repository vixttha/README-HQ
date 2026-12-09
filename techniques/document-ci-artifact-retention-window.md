<!-- catalog
{
  "title": "Document CI artifact retention window",
  "summary": "State when transient workflow artifacts may expire and where durable evidence is available if retained.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ci"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Evidence links depend on CI artifact retention."
}
-->

# Document CI artifact retention window

**Use when.** Evidence links depend on CI artifact retention.

**Problem.** Evidence links depend on CI artifact retention. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** State when transient workflow artifacts may expire and where durable evidence is available if retained.

**Example (illustrative).** A test log download is time-limited; the commit and recorded test scope remain in a durable document.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Open the retained evidence and confirm its availability instead of promising perpetual downloads.

**Evidence.** Primary guidance: [artifact documentation](https://docs.github.com/en/actions/concepts/workflows-and-actions/workflow-artifacts). This is a proposed README adaptation, not an independently observed reader outcome.
