<!-- catalog
{
  "title": "Separate pipeline declaration from resolved execution lock",
  "summary": "Identify editable stage declarations and resolved lock records.",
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
  "use_when": "A data workflow declares stages and tracks resolved state."
}
-->

# Separate pipeline declaration from resolved execution lock

**Use when.** A data workflow declares stages and tracks resolved state.

**Problem.** Readers assume the declaration proves a specific output was produced.

**Practice.** Identify editable stage declarations and resolved lock records.

**Example (illustrative).** dvc.yaml declares steps while dvc.lock records dependencies and outputs.

**Limits.** Match the actual stage, lock, dependency and output settings. A declared pipeline is not execution evidence; use a small authorized fixture and avoid deleting unrelated cached data. The example is illustrative, not an executed result.

**Result to check.** Compare the stage definition with the lock entry.

**Evidence.** [Primary research lead](https://doc.dvc.org/user-guide/project-structure/dvcyaml-files). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
