<!-- catalog
{
  "title": "Document RPC error detail compatibility",
  "summary": "Identify the supported detail schema and how to obtain it in the example client.",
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
  "use_when": "An API returns structured error details beyond a status message."
}
-->

# Document RPC error detail compatibility

**Use when.** An API returns structured error details beyond a status message.

**Problem.** Different client libraries may expose details differently.

**Practice.** Identify the supported detail schema and how to obtain it in the example client.

**Example (illustrative).** The validation fixture returns field-level information through the supported binding.

**Limits.** Match the actual language binding, RPC method and error-detail format. Transport reachability is not operation success; use a harmless failing request to confirm status and recovery scope. The example is illustrative, not an executed result.

**Result to check.** Inspect the status and structured details from the test response.

**Evidence.** [Primary research lead](https://grpc.io/docs/guides/status-codes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
