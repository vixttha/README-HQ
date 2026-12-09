<!-- catalog
{
  "title": "Document snapshot comparison route",
  "summary": "Show the supported way to compare two exact snapshot identities and interpret additions, changes and removals.",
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
  "use_when": "A backup repository retains successive snapshots."
}
-->

# Document snapshot comparison route

**Use when.** A backup repository retains successive snapshots.

**Problem.** Readers cannot identify changes between backups without a reproducible comparison of the intended snapshots.

**Practice.** Show the supported way to compare two exact snapshot identities and interpret additions, changes and removals.

**Example (illustrative).** A fixture comparison identifies a changed document between two backups.

**Limits.** Use a disposable backup repository and separate restore destination for destructive or recovery tests. Snapshot existence does not prove application-level recoverability or authorized retention. The illustrative example is not an executed result.

**Result to check.** Compare the actual snapshots and inspect the documented difference.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
