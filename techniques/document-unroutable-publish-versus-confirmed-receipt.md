<!-- catalog
{
  "title": "Document unroutable publish versus confirmed receipt",
  "summary": "Explain the routing-return behavior configured by the example and how it is checked.",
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
  "use_when": "A broker may confirm a publish that reaches no queue."
}
-->

# Document unroutable publish versus confirmed receipt

**Use when.** A broker may confirm a publish that reaches no queue.

**Problem.** A publisher reports delivery without proving routing to a consumer queue.

**Practice.** Explain the routing-return behavior configured by the example and how it is checked.

**Example (illustrative).** A disposable publish uses an unmatched fixture route and reports the documented outcome.

**Limits.** Use an isolated queue/channel and harmless messages. Publisher confirms, routing returns, consumer acknowledgements and completed business work are distinct; do not assume exactly-once processing. The example is illustrative, not an executed result.

**Result to check.** Publish a test message with no matching binding and inspect confirmation and return signals.

**Evidence.** [Primary research lead](https://www.rabbitmq.com/docs/confirms). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
