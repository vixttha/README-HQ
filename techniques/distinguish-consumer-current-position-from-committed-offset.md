<!-- catalog
{
  "title": "Distinguish consumer current position from committed offset",
  "summary": "Show both positions and describe which one is used for recovery.",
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
  "use_when": "A consumer reads records and commits progress at a separate moment."
}
-->

# Distinguish consumer current position from committed offset

**Use when.** A consumer reads records and commits progress at a separate moment.

**Problem.** A status report may imply restart progress that has not been saved.

**Practice.** Show both positions and describe which one is used for recovery.

**Example (illustrative).** A fixture consumer processes a record but has not yet committed its next position.

**Limits.** Use an isolated consumer group and test topic. Current position, committed offset and retained records are distinct; do not replay production traffic or change production offsets. The example is illustrative, not an executed result.

**Result to check.** Inspect position and committed offset before and after commit.

**Evidence.** [Primary research lead](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
