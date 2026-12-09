<!-- catalog
{
  "title": "Document consumer acknowledgement timing boundary",
  "summary": "State when the consumer acknowledges and what happens if it stops beforehand.",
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
  "use_when": "A consumer chooses when to acknowledge received messages."
}
-->

# Document consumer acknowledgement timing boundary

**Use when.** A consumer chooses when to acknowledge received messages.

**Problem.** Readers cannot tell whether failures before processing completion can be redelivered.

**Practice.** State when the consumer acknowledges and what happens if it stops beforehand.

**Example (illustrative).** A fixture is acknowledged after a local result has been committed.

**Limits.** Use an isolated queue/channel and harmless messages. Publisher confirms, routing returns, consumer acknowledgements and completed business work are distinct; do not assume exactly-once processing. The example is illustrative, not an executed result.

**Result to check.** Stop a disposable consumer before acknowledgement and inspect delivery behavior.

**Evidence.** [Primary research lead](https://www.rabbitmq.com/docs/confirms). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
