<!-- catalog
{
  "title": "Describe webhook delivery attempt versus event identity",
  "summary": "Document which identity associates repeated deliveries with one event.",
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
  "use_when": "A notification can be retried."
}
-->

# Describe webhook delivery attempt versus event identity

**Use when.** A notification can be retried.

**Problem.** Counting every delivery as a new event can repeat a state-changing action after a retry.

**Practice.** Document which identity associates repeated deliveries with one event.

**Example (illustrative).** A retry retains the original event ID.

**Limits.** Match the actual event provider and API contract. Use signed synthetic events and isolated handlers; verify authenticity and duplicate/order handling without publishing secrets or triggering real business actions. The example is illustrative, not an executed result.

**Result to check.** In a sandbox, replay the same event ID and then supply two distinct event IDs for the same business event when applicable; assert only the documented side effect occurs.

**Evidence.** [Primary research lead](https://docs.stripe.com/webhooks). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Handle duplicate events](https://docs.stripe.com/webhooks#handle-duplicate-events). The guide distinguishes repeated event delivery and separately generated duplicate events. Event ID alone may not cover both cases. This is a live reference, not an immutable revision. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.

**Related technique.** [State what event consumers can assume about delivery](state-what-event-consumers-can-assume-about-delivery.md). Specializes the duplicate-identity portion of the general delivery contract. Use this separately only when attempt identity and event identity are both meaningful.
