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

**Problem.** A backup command can finish successfully while excludes or inaccessible source paths leave important data unprotected.

**Practice.** State which source paths and exclusions were actually included; do not imply the entire machine is protected.

**Example (illustrative).** A fixture snapshot contains selected documents but omits excluded temporary files.

**Limits.** Use a disposable backup repository and separate restore destination for destructive or recovery tests. Snapshot existence does not prove application-level recoverability or authorized retention. The illustrative example is not an executed result.

**Result to check.** Back up a synthetic included file and excluded file, inspect the snapshot inventory and restore the included file; report coverage separately from command completion.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Snapshot grouping and exclusions](https://github.com/restic/restic/blob/57c046da833dc5e0f2215ade845ea54155c82b2c/doc/040_backup.rst#L213-L218). The guide describes host/path grouping; source coverage also depends on filters and readable inputs. This establishes source context only; the target check has not been executed.
