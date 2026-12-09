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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the downstream deadline during a delayed fixture request.

**Evidence.** [Primary research lead](https://grpc.io/docs/guides/deadlines/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
