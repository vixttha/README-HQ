<!-- catalog
{
  "title": "Document mixed precision execution mode",
  "summary": "State the actual precision policy and distinguish it from artifact weight precision and output tolerances.",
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
  "use_when": "A model run uses varying numeric precision."
}
-->

# Document mixed precision execution mode

**Use when.** A model run uses varying numeric precision.

**Problem.** A model run uses varying numeric precision. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the actual precision policy and distinguish it from artifact weight precision and output tolerances.

**Example (illustrative).** A fixture uses its documented mixed precision mode while weights have a separate storage format.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the execution configuration and resulting measured outputs.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
