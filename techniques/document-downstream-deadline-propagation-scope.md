<!-- catalog
{
  "title": "Document downstream deadline propagation scope",
  "summary": "State which supported client/server bindings propagate deadlines and where explicit handling is needed.",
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
  "use_when": "A service calls another RPC while handling an upstream request."
}
-->

# Document downstream deadline propagation scope

**Use when.** A service calls another RPC while handling an upstream request.

**Problem.** An internal call may outlive the original request budget.

**Practice.** State which supported client/server bindings propagate deadlines and where explicit handling is needed.

**Example (illustrative).** The gateway passes its remaining budget to the downstream test service.

**Limits.** Use bounded calls to a disposable service. Deadline expiration and cancellation do not imply rollback; inspect any retained effects and applicable propagation support. The example is illustrative, not an executed result.

**Result to check.** Inspect the downstream deadline during a delayed fixture request.

**Evidence.** [Primary research lead](https://grpc.io/docs/guides/deadlines/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
