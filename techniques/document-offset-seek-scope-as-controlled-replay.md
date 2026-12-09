<!-- catalog
{
  "title": "Document offset seek scope as controlled replay",
  "summary": "Separate position adjustment from explicit progress commit and use a disposable group.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "kafka-consumers",
    "research-expansion",
    "expansion-v015"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A consumer supports manually changing its position."
}
-->

# Document offset seek scope as controlled replay

**Use when.** A consumer supports manually changing its position.

**Problem.** Operators accidentally interpret a local seek as a durable group offset change.

**Practice.** Separate position adjustment from explicit progress commit and use a disposable group.

**Example (illustrative).** The replay consumer seeks within one partition without modifying the production group.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the isolated group's position and committed offset.

**Evidence.** [Primary research lead](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
