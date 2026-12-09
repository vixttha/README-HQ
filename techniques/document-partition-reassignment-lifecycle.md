<!-- catalog
{
  "title": "Document partition reassignment lifecycle",
  "summary": "Describe the reassignment callbacks and state cleanup expected by the application.",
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
  "use_when": "Consumer group membership changes while processing records."
}
-->

# Document partition reassignment lifecycle

**Use when.** Consumer group membership changes while processing records.

**Problem.** Readers assume a worker keeps ownership of its partitions for the process lifetime.

**Practice.** Describe the reassignment callbacks and state cleanup expected by the application.

**Example (illustrative).** A test worker flushes relevant state when its partition is revoked.

**Limits.** Use an isolated consumer group and test topic. Current position, committed offset and retained records are distinct; do not replay production traffic or change production offsets. The example is illustrative, not an executed result.

**Result to check.** Start a second fixture worker and observe reassignment handling.

**Evidence.** [Primary research lead](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
