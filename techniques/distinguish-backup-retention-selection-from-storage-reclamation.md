<!-- catalog
{
  "title": "Distinguish backup retention selection from storage reclamation",
  "summary": "Explain the actual distinction between snapshot retention decisions and repository storage cleanup.",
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
  "use_when": "A backup tool removes retained snapshots separately from unused data."
}
-->

# Distinguish backup retention selection from storage reclamation

**Use when.** A backup tool removes retained snapshots separately from unused data.

**Problem.** A backup tool removes retained snapshots separately from unused data. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the actual distinction between snapshot retention decisions and repository storage cleanup.

**Example (illustrative).** A disposable repository drops a selected snapshot before reclaiming unreferenced content through its supported route.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect retention results and remaining fixture snapshots without touching real backups.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
