<!-- catalog
{
  "title": "Explain parameter key granularity in pipelines",
  "summary": "Document tracked parameter keys per stage.",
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
  "use_when": "A data workflow tracks selected configuration values."
}
-->

# Explain parameter key granularity in pipelines

**Use when.** A data workflow tracks selected configuration values.

**Problem.** Readers expect every edit to the configuration file to rerun every stage.

**Practice.** Document tracked parameter keys per stage.

**Example (illustrative).** Training tracks learning rate but not a plotting label.

**Limits.** Match the actual stage, lock, dependency and output settings. A declared pipeline is not execution evidence; use a small authorized fixture and avoid deleting unrelated cached data. The example is illustrative, not an executed result.

**Result to check.** Change both kinds of keys and inspect stage status.

**Evidence.** [Primary research lead](https://doc.dvc.org/user-guide/project-structure/dvcyaml-files). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
