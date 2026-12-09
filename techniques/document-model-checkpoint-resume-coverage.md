<!-- catalog
{
  "title": "Document model checkpoint resume coverage",
  "summary": "Identify which training state is actually retained and distinguish inference loading from resuming training.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "ml-reproducibility",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A training checkpoint can contain more than model weights."
}
-->

# Document model checkpoint resume coverage

**Use when.** A training checkpoint can contain more than model weights.

**Problem.** A training checkpoint can contain more than model weights. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify which training state is actually retained and distinguish inference loading from resuming training.

**Example (illustrative).** A fixture checkpoint contains weights and the documented optimizer and progress state.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Load a disposable checkpoint and inspect the restored fields.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
