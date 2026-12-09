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

**Problem.** Loading content packs in a different order can change overrides or produce conflicts not present in the documented configuration.

**Practice.** Explain the supported ordering and override behavior, including any required base sequence.

**Example (illustrative).** A patch follows its exact base pack in the documented order.

**Limits.** Use the documented engine, target platform and export configuration. Inspect a clean exported build, not merely editor behavior; never include private signing material in a published example. The illustrative example is not an executed result.

**Result to check.** Load a benign fixture in the stated sequence and inspect resource resolution.

**Evidence.** [Primary research lead](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html). Proposed documentation adaptation, not an independently executed target check.
