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

**Result to check.** Create two synthetic snapshots with an added, modified and removed file; compare their exact IDs and confirm reported changes, adding a metadata check only when supported.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Comparing snapshots](https://restic.readthedocs.io/en/v0.19.0/040_backup.html). The previous restore-document lead did not directly document comparison. The versioned backup guide explicitly shows the diff command and content-versus-metadata scope. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
