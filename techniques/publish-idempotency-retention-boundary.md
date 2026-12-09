<!-- catalog
{
  "title": "Publish idempotency retention boundary",
  "summary": "State the documented retention scope and avoid promising indefinite replay safety.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "idempotent-api",
    "research-expansion",
    "expansion-v019",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A service retains operation keys for a limited period."
}
-->

# Publish idempotency retention boundary

**Use when.** A service retains operation keys for a limited period.

**Problem.** Retrying after a provider discards a key may create a new operation rather than replay the prior result.

**Practice.** State the documented retention scope and avoid promising indefinite replay safety.

**Example (illustrative).** An expired key is not treated as a permanent operation record.

**Limits.** Use a provider-supported sandbox and harmless operation. Key scope, parameter matching and retention are implementation-specific; do not promise indefinite replay safety. The example is illustrative, not an executed result.

**Result to check.** Inspect provider policy and test only supported scenarios.

**Evidence.** [Primary research lead](https://docs.stripe.com/api/idempotent_requests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
