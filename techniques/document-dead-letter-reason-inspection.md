<!-- catalog
{
  "title": "Document dead letter reason inspection",
  "summary": "Show how to inspect the broker-provided reason metadata and its limits.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "rabbitmq-dead-letter",
    "research-expansion",
    "expansion-v015"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A dead letter queue contains messages from several failure paths."
}
-->

# Document dead letter reason inspection

**Use when.** A dead letter queue contains messages from several failure paths.

**Problem.** Operators cannot distinguish expiration from rejection or delivery limits.

**Practice.** Show how to inspect the broker-provided reason metadata and its limits.

**Example (illustrative).** A test expired message carries a different recorded reason from a rejected one.

**Limits.** Use an isolated exchange/queue and synthetic messages. Routing, expiration and rejection reasons depend on configuration; dead-letter arrival is not proof of completed recovery. The example is illustrative, not an executed result.

**Result to check.** Create both fixtures and compare their recorded reasons.

**Evidence.** [Primary research lead](https://www.rabbitmq.com/docs/dlx). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
