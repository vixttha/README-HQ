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

**Problem.** A step initiates an operation that takes time. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Name the intermediate state and the actual indication that the next step is available.

**Example (illustrative).** A build reports pending until the completion status appears.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** A reader does not proceed while the operation is still running.

**Evidence.** [Primary research lead](https://developers.google.com/style/procedures). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.
