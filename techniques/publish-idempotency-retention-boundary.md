<!-- catalog
{
  "title": "Publish idempotency retention boundary",
  "summary": "State the documented retention scope and avoid promising indefinite replay safety.",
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
  "use_when": "A service retains operation keys for a limited period."
}
-->

# Publish idempotency retention boundary

**Use when.** A service retains operation keys for a limited period.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** State the documented retention scope and avoid promising indefinite replay safety.

**Example (illustrative).** An expired key is not treated as a permanent operation record.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect provider policy and test only supported scenarios.

**Evidence.** [Primary research lead](https://docs.stripe.com/api/idempotent_requests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
