<!-- catalog
{
  "title": "Document backup repository identity",
  "summary": "Name the authorized destination and distinguish it from the source paths being protected.",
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
  "use_when": "A tool manages several backup repositories."
}
-->

# Document backup repository identity

**Use when.** A tool manages several backup repositories.

**Problem.** An operator can restore from or prune the wrong backup repository if its identity is not verified.

**Practice.** Name the authorized destination and distinguish it from the source paths being protected.

**Example (illustrative).** A fixture backs up a sample directory to a separate disposable repository.

**Limits.** Use a disposable backup repository and separate restore destination for destructive or recovery tests. Snapshot existence does not prove application-level recoverability or authorized retention. The illustrative example is not an executed result.

**Result to check.** Inspect source and repository identity before creating a backup.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
