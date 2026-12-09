<!-- catalog
{
  "title": "Document dead letter routing destination",
  "summary": "Map the originating queue to its dead letter destination and routing rule.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "rabbitmq-dead-letter",
    "research-expansion",
    "expansion-v015"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A queue forwards rejected or expired messages to a dead letter exchange."
}
-->

# Document dead letter routing destination

**Use when.** A queue forwards rejected or expired messages to a dead letter exchange.

**Problem.** Operators cannot locate the discarded work.

**Practice.** Map the originating queue to its dead letter destination and routing rule.

**Example (illustrative).** A disposable jobs queue sends rejected fixtures to a separate inspection queue.

**Limits.** Use an isolated exchange/queue and synthetic messages. Routing, expiration and rejection reasons depend on configuration; dead-letter arrival is not proof of completed recovery. The example is illustrative, not an executed result.

**Result to check.** Reject a harmless fixture and confirm its destination.

**Evidence.** [Primary research lead](https://www.rabbitmq.com/docs/dlx). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
