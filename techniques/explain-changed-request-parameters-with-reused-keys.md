<!-- catalog
{
  "title": "Explain changed request parameters with reused keys",
  "summary": "State what happens when a reused key accompanies different parameters.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "idempotent-api",
    "research-expansion",
    "expansion-v019"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An API compares retries to prior requests."
}
-->

# Explain changed request parameters with reused keys

**Use when.** An API compares retries to prior requests.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** State what happens when a reused key accompanies different parameters.

**Example (illustrative).** A test request changes its description while reusing the key.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Observe the documented mismatch response in sandbox.

**Evidence.** [Primary research lead](https://docs.stripe.com/api/idempotent_requests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
