<!-- catalog
{
  "title": "Document webhook signature input preservation",
  "summary": "Explain which original request representation the verification routine needs.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "webhooks",
    "research-expansion",
    "expansion-v019"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A webhook authenticates the incoming payload."
}
-->

# Document webhook signature input preservation

**Use when.** A webhook authenticates the incoming payload.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Explain which original request representation the verification routine needs.

**Example (illustrative).** A test handler verifies the unmodified request body.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Verify a signed test fixture and a modified fixture.

**Evidence.** [Primary research lead](https://docs.stripe.com/webhooks). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
