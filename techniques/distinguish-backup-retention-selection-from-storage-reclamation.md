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

**Problem.** Selecting snapshots for retention does not necessarily reclaim their underlying storage immediately.

**Practice.** Explain the actual distinction between snapshot retention decisions and repository storage cleanup.

**Example (illustrative).** A disposable repository drops a selected snapshot before reclaiming unreferenced content through its supported route.

**Limits.** Use a disposable backup repository and separate restore destination for destructive or recovery tests. Snapshot existence does not prove application-level recoverability or authorized retention. The illustrative example is not an executed result.

**Result to check.** Inspect retention results and remaining fixture snapshots without touching real backups.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
