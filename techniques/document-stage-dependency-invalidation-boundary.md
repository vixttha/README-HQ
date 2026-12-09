<!-- catalog
{
  "title": "Document stage dependency invalidation boundary",
  "summary": "List dependency files and relevant parameters explicitly.",
  "tasks": [
    "handoff",
    "verification"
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
  "use_when": "A pipeline tracks declared inputs."
}
-->

# Document stage dependency invalidation boundary

**Use when.** A pipeline tracks declared inputs.

**Problem.** Changing an undeclared input does not invalidate the stage.

**Practice.** List dependency files and relevant parameters explicitly.

**Example (illustrative).** Training depends on a dataset and a configuration key.

**Limits.** Match the actual stage, lock, dependency and output settings. A declared pipeline is not execution evidence; use a small authorized fixture and avoid deleting unrelated cached data. The example is illustrative, not an executed result.

**Result to check.** Modify a test dependency and inspect reproduction planning.

**Evidence.** [Primary research lead](https://doc.dvc.org/user-guide/project-structure/dvcyaml-files). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
