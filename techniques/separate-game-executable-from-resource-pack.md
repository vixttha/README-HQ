<!-- catalog
{
  "title": "Separate game executable from resource pack",
  "summary": "Identify which files must remain together and how a standalone package differs from an external pack.",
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
  "use_when": "A distribution includes executable and data artifacts."
}
-->

# Separate game executable from resource pack

**Use when.** A distribution includes executable and data artifacts.

**Problem.** A distribution includes executable and data artifacts. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Identify which files must remain together and how a standalone package differs from an external pack.

**Example (illustrative).** A launcher expects its accompanying resource pack in the documented location.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Start the disposable exported build with the expected file layout.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
