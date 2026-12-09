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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Invoke a valid and invalid fixture and inspect final RPC status.

**Evidence.** [Primary research lead](https://grpc.io/docs/guides/status-codes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
