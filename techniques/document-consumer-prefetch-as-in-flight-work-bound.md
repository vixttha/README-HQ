<!-- catalog
{
  "title": "Document consumer prefetch as in-flight work bound",
  "summary": "Explain the selected prefetch scope and its intended effect on unacknowledged work.",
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
  "use_when": "A consumer uses a broker prefetch setting."
}
-->

# Document consumer prefetch as in-flight work bound

**Use when.** A consumer uses a broker prefetch setting.

**Problem.** Readers equate configured worker count with outstanding deliveries.

**Practice.** Explain the selected prefetch scope and its intended effect on unacknowledged work.

**Example (illustrative).** A test consumer permits a small bounded set of unacknowledged messages.

**Limits.** Use an isolated queue/channel and harmless messages. Publisher confirms, routing returns, consumer acknowledgements and completed business work are distinct; do not assume exactly-once processing. The example is illustrative, not an executed result.

**Result to check.** Pause a fixture consumer and inspect outstanding deliveries.

**Evidence.** [Primary research lead](https://www.rabbitmq.com/docs/confirms). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
