<!-- catalog
{
  "title": "Document webhook signature input preservation",
  "summary": "Explain which original request representation the verification routine needs.",
  "tasks": [
    "handoff",
    "verification",
    "first-result"
  ],
  "tags": [
    "webhooks",
    "research-expansion",
    "expansion-v019",
    "api"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A webhook authenticates the incoming payload."
}
-->

# Document webhook signature input preservation

**Use when.** A webhook authenticates the incoming payload.

**Problem.** Parsing and reserializing a request can alter signed bytes and reject a valid notification.

**Practice.** Explain which original request representation the verification routine needs.

**Example (illustrative).** A test handler verifies the unmodified request body.

**Limits.** Match the actual event provider and API contract. Use signed synthetic events and isolated handlers; verify authenticity and duplicate/order handling without publishing secrets or triggering real business actions. The example is illustrative, not an executed result.

**Result to check.** Use synthetic signed payload bytes, verify them successfully, then modify whitespace and confirm the signature check rejects the changed representation; never use production secrets.

**Evidence.** [Primary research lead](https://docs.stripe.com/webhooks). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Don't manipulate the raw body request](https://docs.stripe.com/webhooks). The provider requires the original request body for signature verification. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
