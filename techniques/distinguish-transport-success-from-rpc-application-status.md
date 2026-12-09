<!-- catalog
{
  "title": "Distinguish transport success from RPC application status",
  "summary": "Show how the chosen client reports final RPC status and a representative failure.",
  "tasks": [
    "first-result"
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
  "use_when": "A gRPC service reports operation results through RPC status."
}
-->

# Distinguish transport success from RPC application status

**Use when.** A gRPC service reports operation results through RPC status.

**Problem.** Readers interpret an established network connection as a successful operation.

**Practice.** Show how the chosen client reports final RPC status and a representative failure.

**Example (illustrative).** A reachable service rejects an invalid request with its documented status.

**Limits.** Match the actual language binding, RPC method and error-detail format. Transport reachability is not operation success; use a harmless failing request to confirm status and recovery scope. The example is illustrative, not an executed result.

**Result to check.** Invoke a valid and invalid fixture and inspect final RPC status.

**Evidence.** [Primary research lead](https://grpc.io/docs/guides/status-codes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
