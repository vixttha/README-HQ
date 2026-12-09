<!-- catalog
{
  "title": "Document selective restore path mapping",
  "summary": "Name how snapshot-relative paths map to the destination and avoid assuming the original absolute path is used.",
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
  "use_when": "A backup tool can restore a subtree or selected file."
}
-->

# Document selective restore path mapping

**Use when.** A backup tool can restore a subtree or selected file.

**Problem.** A backup tool can restore a subtree or selected file. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name how snapshot-relative paths map to the destination and avoid assuming the original absolute path is used.

**Example (illustrative).** A selected fixture subfolder restores beneath a dedicated temporary destination.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the restored file tree against the expected path mapping.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
