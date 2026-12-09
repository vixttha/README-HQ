<!-- catalog
{
  "title": "Document dataset feature decoding boundary",
  "summary": "Explain which values are stored and which are materialized by the reader library.",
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
  "use_when": "A dataset stores raw values and may decode them on access."
}
-->

# Document dataset feature decoding boundary

**Use when.** A dataset stores raw values and may decode them on access.

**Problem.** A dataset stores raw values and may decode them on access. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain which values are stored and which are materialized by the reader library.

**Example (illustrative).** An audio record has a stored reference and a decoded sample representation.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect raw metadata and the decoded fixture result separately.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
