<!-- catalog
{
  "title": "Document consumer group as independent progress identity",
  "summary": "Name the group used by each example and its effect on stored progress.",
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
  "use_when": "Several consumers read the same topic."
}
-->

# Document consumer group as independent progress identity

**Use when.** Several consumers read the same topic.

**Problem.** Readers expect changing the group identity to preserve previous progress.

**Practice.** Name the group used by each example and its effect on stored progress.

**Example (illustrative).** A disposable replay group reads independently from the normal test group.

**Limits.** Use an isolated consumer group and test topic. Current position, committed offset and retained records are distinct; do not replay production traffic or change production offsets. The example is illustrative, not an executed result.

**Result to check.** Compare offsets for the two fixture groups.

**Evidence.** [Primary research lead](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
