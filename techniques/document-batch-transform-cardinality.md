<!-- catalog
{
  "title": "Document batch transform cardinality",
  "summary": "Explain whether a transform preserves, expands or filters row count and how output fields stay aligned.",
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
  "use_when": "A data transformation consumes and emits batches."
}
-->

# Document batch transform cardinality

**Use when.** A data transformation consumes and emits batches.

**Problem.** A data transformation consumes and emits batches. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain whether a transform preserves, expands or filters row count and how output fields stay aligned.

**Example (illustrative).** A chunking transform emits multiple segments per original example.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Check row counts and field alignment for a small synthetic batch.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
