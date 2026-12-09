<!-- catalog
{
  "title": "Separate backup completion from source coverage",
  "summary": "State which source paths and exclusions were actually included; do not imply the entire machine is protected.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "backup-systems",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A backup command reports a saved snapshot."
}
-->

# Separate backup completion from source coverage

**Use when.** A backup command reports a saved snapshot.

**Problem.** A backup command reports a saved snapshot. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State which source paths and exclusions were actually included; do not imply the entire machine is protected.

**Example (illustrative).** A fixture snapshot contains selected documents but omits excluded temporary files.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the saved snapshot inventory against the configured source selection.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
