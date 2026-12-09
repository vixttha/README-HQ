<!-- catalog
{
  "title": "Document retry level for RPC failures",
  "summary": "Map representative statuses to call retry, workflow restart or explicit repair as appropriate.",
  "tasks": [
    "first-result",
    "verification"
  ],
  "tags": [
    "grpc-contracts",
    "research-expansion",
    "expansion-v015",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A service defines errors with different recovery scopes."
}
-->

# Document retry level for RPC failures

**Use when.** A service defines errors with different recovery scopes.

**Problem.** A client retries one call when a higher-level operation needs restarting.

**Practice.** Map representative statuses to call retry, workflow restart or explicit repair as appropriate.

**Example (illustrative).** A stale transaction restarts the documented transaction sequence.

**Limits.** Match the actual language binding, RPC method and error-detail format. Transport reachability is not operation success; use a harmless failing request to confirm status and recovery scope. The example is illustrative, not an executed result.

**Result to check.** Trigger a safe fixture error and follow its specified recovery route.

**Evidence.** [Primary research lead](https://grpc.io/docs/guides/status-codes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
