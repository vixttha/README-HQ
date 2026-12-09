<!-- catalog
{
  "title": "Explain export credential storage boundary",
  "summary": "State which settings are shareable and which credential material must stay out of the repository.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "game-export",
    "research-expansion",
    "application"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A platform export uses signing credentials or tokens."
}
-->

# Explain export credential storage boundary

**Use when.** A platform export uses signing credentials or tokens.

**Problem.** A platform export uses signing credentials or tokens. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State which settings are shareable and which credential material must stay out of the repository.

**Example (illustrative).** A preset is tracked but private signing inputs use the authorized external mechanism.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect a sample checkout for the documented configuration without exposing credentials.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
