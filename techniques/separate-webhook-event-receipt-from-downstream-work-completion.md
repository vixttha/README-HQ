<!-- catalog
{
  "title": "Separate webhook event receipt from downstream work completion",
  "summary": "Document acknowledgment and durable processing as separate milestones.",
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
  "use_when": "A service receives asynchronous notifications."
}
-->

# Separate webhook event receipt from downstream work completion

**Use when.** A service receives asynchronous notifications.

**Problem.** An acknowledged event can remain unprocessed, making a producer report business completion too early.

**Practice.** Document acknowledgment and durable processing as separate milestones.

**Example (illustrative).** A test endpoint accepts an event before a worker processes it.

**Limits.** Match the actual event provider and API contract. Use signed synthetic events and isolated handlers; verify authenticity and duplicate/order handling without publishing secrets or triggering real business actions. The example is illustrative, not an executed result.

**Result to check.** Trace the event to the final processing record.

**Evidence.** [Primary research lead](https://docs.stripe.com/webhooks). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Related technique.** [separate broker publish confirmation from consumer processing completion](separate-broker-publish-confirmation-from-consumer-processing-completion.md). A webhook receiver acknowledges a provider event at the HTTP boundary; the broker technique separately documents publisher confirmation and consumer acknowledgment semantics.
