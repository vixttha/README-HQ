<!-- catalog
{
  "title": "Document idempotency key operation identity",
  "summary": "Explain how one logical operation retains one key.",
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
  "use_when": "An API supports retried state-changing requests."
}
-->

# Document idempotency key operation identity

**Use when.** An API supports retried state-changing requests.

**Problem.** A fresh key on every retry can duplicate operations after a lost response.

**Practice.** Explain how one logical operation retains one key.

**Example (illustrative).** A network retry reuses its original operation key.

**Limits.** Use a provider-supported sandbox and harmless operation. Key scope, parameter matching and retention are implementation-specific; do not promise indefinite replay safety. The example is illustrative, not an executed result.

**Result to check.** In the provider sandbox, repeat the same harmless request and key after a simulated lost response; inspect object identity and verify that no extra object is created.

**Evidence.** [Primary research lead](https://docs.stripe.com/api/idempotent_requests). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Idempotent requests](https://docs.stripe.com/api/idempotent_requests). The guide describes client-generated keys for retrying one logical request and warns against sensitive data in keys. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
