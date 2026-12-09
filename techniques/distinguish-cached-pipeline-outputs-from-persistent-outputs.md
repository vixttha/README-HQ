<!-- catalog
{
  "title": "Distinguish cached pipeline outputs from persistent outputs",
  "summary": "State output options and their lifecycle implications.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "dvc-pipeline",
    "research-expansion",
    "expansion-v018",
    "data",
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A stage has special output retention settings."
}
-->

# Distinguish cached pipeline outputs from persistent outputs

**Use when.** A stage has special output retention settings.

**Problem.** Maintainers assume all outputs are recreated or cached identically.

**Practice.** State output options and their lifecycle implications.

**Example (illustrative).** A persistent experiment directory is intentionally retained.

**Limits.** Match the actual stage, lock, dependency and output settings. A declared pipeline is not execution evidence; use a small authorized fixture and avoid deleting unrelated cached data. The example is illustrative, not an executed result.

**Result to check.** Review stage configuration and test reproduction behavior.

**Evidence.** [Primary research lead](https://doc.dvc.org/user-guide/project-structure/dvcyaml-files). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
