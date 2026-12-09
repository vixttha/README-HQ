<!-- catalog
{
  "title": "Document missing committed offset initial behavior",
  "summary": "State the configured reset behavior and use an isolated group in the example.",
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
  "use_when": "A new group lacks previously stored progress."
}
-->

# Document missing committed offset initial behavior

**Use when.** A new group lacks previously stored progress.

**Problem.** Readers cannot predict whether retained records will be consumed.

**Practice.** State the configured reset behavior and use an isolated group in the example.

**Example (illustrative).** A disposable group begins at the earliest retained offset when configured accordingly.

**Limits.** Use an isolated consumer group and test topic. Current position, committed offset and retained records are distinct; do not replay production traffic or change production offsets. The example is illustrative, not an executed result.

**Result to check.** Start a fresh group and inspect the first consumed fixture.

**Evidence.** [Primary research lead](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
