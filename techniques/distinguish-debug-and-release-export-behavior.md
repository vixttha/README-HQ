<!-- catalog
{
  "title": "Distinguish debug and release export behavior",
  "summary": "Describe actual differences relevant to testing and distribution without assuming all debugging behavior is removed.",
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
  "use_when": "A game can be exported in debug or release form."
}
-->

# Distinguish debug and release export behavior

**Use when.** A game can be exported in debug or release form.

**Problem.** A debug export can differ from the distributed release in diagnostics, configuration or behavior, invalidating release-only claims.

**Practice.** Describe actual differences relevant to testing and distribution without assuming all debugging behavior is removed.

**Example (illustrative).** A debug export enables documented diagnostic output while a release follows a separate configuration.

**Limits.** Use the documented engine, target platform and export configuration. Inspect a clean exported build, not merely editor behavior; never include private signing material in a published example. The illustrative example is not an executed result.

**Result to check.** Compare two fixture exports against their declared settings.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
