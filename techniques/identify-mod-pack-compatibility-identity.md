<!-- catalog
{
  "title": "Identify mod pack compatibility identity",
  "summary": "State the base build or pack identity and the actual compatibility requirement for add-on content.",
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
  "use_when": "A game accepts separate content packs or patches."
}
-->

# Identify mod pack compatibility identity

**Use when.** A game accepts separate content packs or patches.

**Problem.** A mod pack can target a different game, loader or content revision even when its own version name appears compatible.

**Practice.** State the base build or pack identity and the actual compatibility requirement for add-on content.

**Example (illustrative).** A patch is documented for a specific base pack digest.

**Limits.** Use the documented engine, target platform and export configuration. Inspect a clean exported build, not merely editor behavior; never include private signing material in a published example. The illustrative example is not an executed result.

**Result to check.** Inspect the base and patch identities before loading a disposable fixture.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
