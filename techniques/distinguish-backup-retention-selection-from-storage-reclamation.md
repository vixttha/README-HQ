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

**Result to check.** In an isolated repository with synthetic snapshots, preview selection and inspect retained snapshot identities separately from reclaimed storage; never prune a live repository for this example.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Forget and prune](https://github.com/restic/restic/blob/57c046da833dc5e0f2215ade845ea54155c82b2c/doc/060_forget.rst#L19-L22). The documentation separates removing snapshot references from reclaiming unreferenced storage. This establishes source context only; the target check has not been executed.
