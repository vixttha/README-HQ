<!-- catalog
{
  "title": "Document worker randomness initialization",
  "summary": "State how worker randomness is initialized and distinguish it from the main process seed.",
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
  "use_when": "A data loader uses multiple workers."
}
-->

# Document worker randomness initialization

**Use when.** A data loader uses multiple workers.

**Problem.** A data loader uses multiple workers. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State how worker randomness is initialized and distinguish it from the main process seed.

**Example (illustrative).** A fixture gives each data-loading worker its configured seed route.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect worker-specific synthetic random outputs across repeated runs.

**Evidence.** [Primary research lead](https://docs.pytorch.org/docs/stable/notes/randomness.html). Proposed documentation adaptation, not an independently executed target check.
