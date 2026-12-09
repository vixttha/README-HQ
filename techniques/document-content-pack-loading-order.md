<!-- catalog
{
  "title": "Document content pack loading order",
  "summary": "Explain the supported ordering and override behavior, including any required base sequence.",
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
  "use_when": "A game loads multiple content packs."
}
-->

# Document content pack loading order

**Use when.** A game loads multiple content packs.

**Problem.** A game loads multiple content packs. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the supported ordering and override behavior, including any required base sequence.

**Example (illustrative).** A patch follows its exact base pack in the documented order.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Load a benign fixture in the stated sequence and inspect resource resolution.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
