<!-- catalog
{
  "title": "Distinguish host bind mount from managed volume",
  "summary": "Name each mount type, source, destination and data ownership.",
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
  "use_when": "A Compose service supports both persistent storage styles."
}
-->

# Distinguish host bind mount from managed volume

**Use when.** A Compose service supports both persistent storage styles.

**Problem.** Users search the checkout for data stored in a managed volume.

**Practice.** Name each mount type, source, destination and data ownership.

**Example (illustrative).** A source checkout is bind-mounted while database data uses a named volume.

**Limits.** Use disposable volumes and distinct test project names. Bind mounts, external volumes and named volumes have different ownership; do not delete shared or live data during teardown. The example is illustrative, not an executed result.

**Result to check.** Inspect actual mount types and locations in a disposable stack.

**Evidence.** [Primary research lead](https://docs.docker.com/reference/compose-file/volumes/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
