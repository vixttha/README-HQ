<!-- catalog
{
  "title": "Document a waiting state and its completion signal",
  "summary": "Name the intermediate state and the actual indication that the next step is available.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "writing",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A step initiates an operation that takes time."
}
-->

# Document a waiting state and its completion signal

**Use when.** A step initiates an operation that takes time.

**Problem.** A reader may advance before an asynchronous operation is ready or repeat an action that is already pending.

**Practice.** Name the intermediate state and the actual indication that the next step is available.

**Example (illustrative).** A build reports pending until the completion status appears.

**Limits.** Do not convert an estimate into a guaranteed duration or advise repeated submissions without knowing their effects. The example is illustrative, not an executed result.

**Result to check.** Observe a synthetic pending operation and its documented completion signal; verify that the next step becomes applicable only at the intended state. Record the separate failure or timeout indication.

**Evidence.** [Google developer documentation style guide](https://developers.google.com/style/procedures#steps-with-results-or-justifications). An action and its resulting response can guide the reader to the next step. Live guidance inspected; target execution and README adoption remain unverified.
