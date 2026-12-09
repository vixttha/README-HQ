<!-- catalog
{
  "title": "Explain changed request parameters with reused keys",
  "summary": "State what happens when a reused key accompanies different parameters.",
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
  "use_when": "An API compares retries to prior requests."
}
-->

# Explain changed request parameters with reused keys

**Use when.** An API compares retries to prior requests.

**Problem.** Reusing an operation key for a different payload may be rejected or confused with the earlier operation.

**Practice.** State what happens when a reused key accompanies different parameters.

**Example (illustrative).** A test request changes its description while reusing the key.

**Limits.** Use a provider-supported sandbox and harmless operation. Key scope, parameter matching and retention are implementation-specific; do not promise indefinite replay safety. The example is illustrative, not an executed result.

**Result to check.** Observe the documented mismatch response in sandbox.

**Evidence.** [Primary research lead](https://docs.stripe.com/api/idempotent_requests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
