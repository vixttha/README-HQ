<!-- catalog
{
  "title": "Distinguish dataset cache footprint from source size",
  "summary": "Describe measured or documented storage components separately from the downloaded source bytes.",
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
  "use_when": "Preparing a dataset may create additional local files."
}
-->

# Distinguish dataset cache footprint from source size

**Use when.** Preparing a dataset may create additional local files.

**Problem.** Preparing a dataset may create additional local files. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe measured or documented storage components separately from the downloaded source bytes.

**Example (illustrative).** A processed cache occupies storage in addition to its input archive.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Measure a disposable small dataset preparation without generalizing to all datasets.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
