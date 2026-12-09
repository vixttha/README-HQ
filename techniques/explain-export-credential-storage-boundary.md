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

**Problem.** An export preset can refer to secret signing material that should not be copied into public project files or examples.

**Practice.** State which settings are shareable and which credential material must stay out of the repository.

**Example (illustrative).** A preset is tracked but private signing inputs use the authorized external mechanism.

**Limits.** Use the documented engine, target platform and export configuration. Inspect a clean exported build, not merely editor behavior; never include private signing material in a published example. The illustrative example is not an executed result.

**Result to check.** Inspect a sample checkout for the documented configuration without exposing credentials.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
