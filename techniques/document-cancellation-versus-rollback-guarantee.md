<!-- catalog
{
  "title": "Document cancellation versus rollback guarantee",
  "summary": "Describe what cancellation stops and what effects require separate recovery.",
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
  "use_when": "A client can cancel a remote operation."
}
-->

# Document cancellation versus rollback guarantee

**Use when.** A client can cancel a remote operation.

**Problem.** Readers assume cancellation reverses every prior server-side effect.

**Practice.** Describe what cancellation stops and what effects require separate recovery.

**Example (illustrative).** A cancelled processing request stops future work but does not imply deletion of an earlier stored result.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Cancel a harmless test operation and inspect its documented final state.

**Evidence.** [Primary research lead](https://grpc.io/docs/guides/deadlines/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
