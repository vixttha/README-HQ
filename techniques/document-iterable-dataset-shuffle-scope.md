<!-- catalog
{
  "title": "Document iterable dataset shuffle scope",
  "summary": "Explain the configured shuffle method and distinguish it from a guaranteed global permutation.",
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
  "use_when": "An iterable dataset uses bounded shuffling."
}
-->

# Document iterable dataset shuffle scope

**Use when.** An iterable dataset uses bounded shuffling.

**Problem.** An iterable dataset uses bounded shuffling. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the configured shuffle method and distinguish it from a guaranteed global permutation.

**Example (illustrative).** A stream shuffles within its configured buffer.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the configured method and sample ordering without claiming full randomization.

**Evidence.** [Primary research lead](https://huggingface.co/docs/datasets/en/stream). Proposed documentation adaptation, not an independently executed target check.
