<!-- catalog
{
  "title": "Document explicit volume name across project copies",
  "summary": "Call out each fixed volume name and whether shared use is intended.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "compose-storage",
    "research-expansion",
    "expansion-v014",
    "docker",
    "container"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A stack overrides the generated name of a volume."
}
-->

# Document explicit volume name across project copies

**Use when.** A stack overrides the generated name of a volume.

**Problem.** Two test deployments may unknowingly share data.

**Practice.** Call out each fixed volume name and whether shared use is intended.

**Example (illustrative).** A fixed shared-fixtures volume is intentionally common to two test projects.

**Limits.** Use disposable volumes and distinct test project names. Bind mounts, external volumes and named volumes have different ownership; do not delete shared or live data during teardown. The example is illustrative, not an executed result.

**Result to check.** Inspect the two stack definitions and actual volume names.

**Evidence.** [Primary research lead](https://docs.docker.com/reference/compose-file/volumes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
