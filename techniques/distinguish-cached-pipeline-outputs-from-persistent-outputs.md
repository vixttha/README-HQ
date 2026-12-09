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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Review stage configuration and test reproduction behavior.

**Evidence.** [Primary research lead](https://doc.dvc.org/user-guide/project-structure/dvcyaml-files). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
