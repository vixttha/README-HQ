<!-- catalog
{
  "title": "Separate broker publish confirmation from consumer processing completion",
  "summary": "Show the publish confirmation and separate application completion evidence.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "rabbitmq-delivery",
    "research-expansion",
    "expansion-v015"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A message broker confirms publication before downstream processing."
}
-->

# Separate broker publish confirmation from consumer processing completion

**Use when.** A message broker confirms publication before downstream processing.

**Problem.** Producers report completed business work from a broker-only signal.

**Practice.** Show the publish confirmation and separate application completion evidence.

**Example (illustrative).** A test publisher receives confirmation while the worker later emits a result.

**Limits.** Use an isolated queue/channel and harmless messages. Publisher confirms, routing returns, consumer acknowledgements and completed business work are distinct; do not assume exactly-once processing. The example is illustrative, not an executed result.

**Result to check.** Observe both stages for a fixture message.

**Evidence.** [Primary research lead](https://www.rabbitmq.com/docs/confirms). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Related technique.** [separate webhook event receipt from downstream work completion](separate-webhook-event-receipt-from-downstream-work-completion.md). Broker publisher confirmation, consumer acknowledgment and business completion are distinct transport/application milestones; the webhook record concerns HTTP event receipt and subsequent processing.
