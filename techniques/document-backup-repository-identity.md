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

**Result to check.** Read the identity and snapshot list of a disposable repository and compare the stated source paths before any backup or restore action.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Repository preparation](https://github.com/restic/restic/blob/57c046da833dc5e0f2215ade845ea54155c82b2c/doc/030_preparing_a_new_repo.rst#L17-L21). The guide identifies the storage destination as the repository, distinct from backed-up input paths. This establishes source context only; the target check has not been executed.
