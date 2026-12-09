<!-- catalog
{
  "title": "Document dataset streaming resume state",
  "summary": "Describe what is retained and the conditions under which continuation is supported.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "dataset-processing",
    "research-expansion",
    "data",
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A data pipeline can resume iteration from saved state."
}
-->

# Document dataset streaming resume state

**Use when.** A data pipeline can resume iteration from saved state.

**Problem.** Restarting a streaming iteration without its supported state may skip or replay records.

**Practice.** Describe what is retained and the conditions under which continuation is supported.

**Example (illustrative).** A fixture resumes from a recorded iterator state under the matching configuration.

**Limits.** Resume can reread the current shard. Do not promise exact continuation with shuffle or changed data/worker configuration. The example and proposed check are not target execution evidence.

**Result to check.** Checkpoint an unshuffled synthetic iterator, resume using state_dict/load_state_dict, and compare its remaining IDs; separately document the shuffle-buffer caveat.

**Evidence.** [Inspected source documentation](https://github.com/huggingface/datasets/blob/47755a1fb06c03c385e97484f0cc32faeeb8a483/docs/source/stream.mdx#L524-L577). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** Iterator state tracks position within a shard; checkpoint resume can lose buffered shuffle examples. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document dataset iteration order assumptions](document-dataset-iteration-order-assumptions.md). Continuation from a saved position, rather than ordering of a fresh iteration.
