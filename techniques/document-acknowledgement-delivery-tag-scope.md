<!-- catalog
{
  "title": "Document acknowledgement delivery tag scope",
  "summary": "Name the channel ownership rule in the example and avoid presenting tags as durable message IDs.",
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
  "use_when": "A consumer acknowledges a delivery using a channel-specific identifier."
}
-->

# Document acknowledgement delivery tag scope

**Use when.** A consumer acknowledges a delivery using a channel-specific identifier.

**Problem.** Clients reuse identifiers across unrelated channels.

**Practice.** Name the channel ownership rule in the example and avoid presenting tags as durable message IDs.

**Example (illustrative).** The consumer acknowledges using the channel that delivered the message.

**Limits.** Use an isolated queue/channel and harmless messages. Publisher confirms, routing returns, consumer acknowledgements and completed business work are distinct; do not assume exactly-once processing. The example is illustrative, not an executed result.

**Result to check.** Inspect the chosen client's acknowledgement route.

**Evidence.** [Primary research lead](https://www.rabbitmq.com/docs/confirms). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
