<!-- catalog
{
  "title": "Document externally managed compose volume requirement",
  "summary": "Name the required external volume and explain who creates it.",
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
  "use_when": "A Compose stack references a pre-existing volume."
}
-->

# Document externally managed compose volume requirement

**Use when.** A Compose stack references a pre-existing volume.

**Problem.** Users expect the stack to provision storage it does not own.

**Practice.** Name the required external volume and explain who creates it.

**Example (illustrative).** The backup-reader stack mounts a volume created by the database stack.

**Limits.** Use disposable volumes and distinct test project names. Bind mounts, external volumes and named volumes have different ownership; do not delete shared or live data during teardown. The example is illustrative, not an executed result.

**Result to check.** Start a disposable stack with the expected volume and inspect the mount.

**Evidence.** [Primary research lead](https://docs.docker.com/reference/compose-file/volumes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
