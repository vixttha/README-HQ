<!-- catalog
{
  "title": "Document caller deadline budget",
  "summary": "Show where a client sets a bounded deadline and what timeout means for the operation.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "grpc-lifecycle",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A remote procedure call may run longer than its caller expects."
}
-->

# Document caller deadline budget

**Use when.** A remote procedure call may run longer than its caller expects.

**Problem.** A demo can hang indefinitely or choose an unsuitable timeout.

**Practice.** Show where a client sets a bounded deadline and what timeout means for the operation.

**Example (illustrative).** The disposable health query uses a short explicit deadline.

**Limits.** Use bounded calls to a disposable service. Deadline expiration and cancellation do not imply rollback; inspect any retained effects and applicable propagation support. The example is illustrative, not an executed result.

**Result to check.** Run the fixture with a deliberate delay and inspect the timeout outcome.

**Evidence.** [Primary research lead](https://grpc.io/docs/guides/deadlines/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
