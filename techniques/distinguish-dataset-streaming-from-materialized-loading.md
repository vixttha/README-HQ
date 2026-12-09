<!-- catalog
{
  "title": "Distinguish dataset streaming from materialized loading",
  "summary": "Describe the supported access mode and the operations or guarantees it changes.",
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
  "use_when": "A dataset is available through iterable or fully materialized access."
}
-->

# Distinguish dataset streaming from materialized loading

**Use when.** A dataset is available through iterable or fully materialized access.

**Problem.** A dataset is available through iterable or fully materialized access. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe the supported access mode and the operations or guarantees it changes.

**Example (illustrative).** A streamed sample can begin before the full dataset is downloaded.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the documented iteration behavior with a materialized fixture.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
