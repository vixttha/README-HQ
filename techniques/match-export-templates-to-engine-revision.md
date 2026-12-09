<!-- catalog
{
  "title": "Match export templates to engine revision",
  "summary": "Name the supported editor and template version and link their actual acquisition route.",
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
  "use_when": "A game build requires engine-specific export templates."
}
-->

# Match export templates to engine revision

**Use when.** A game build requires engine-specific export templates.

**Problem.** Export templates from an incompatible engine version can create failed or invalid distribution artifacts.

**Practice.** Name the supported editor and template version and link their actual acquisition route.

**Example (illustrative).** A project uses templates matching its declared engine version.

**Limits.** Use the documented engine, target platform and export configuration. Inspect a clean exported build, not merely editor behavior; never include private signing material in a published example. The illustrative example is not an executed result.

**Result to check.** Export a disposable project using the named version pair.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
