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

**Problem.** A game executable may require a separate resource pack, so distributing only the launcher can fail on a clean machine.

**Practice.** Identify which files must remain together and how a standalone package differs from an external pack.

**Example (illustrative).** A launcher expects its accompanying resource pack in the documented location.

**Limits.** Use the documented engine, target platform and export configuration. Inspect a clean exported build, not merely editor behavior; never include private signing material in a published example. The illustrative example is not an executed result.

**Result to check.** Start the disposable exported build with the expected file layout.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
