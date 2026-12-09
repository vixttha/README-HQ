<!-- catalog
{
  "title": "Document incremental snapshot reference semantics",
  "summary": "Explain how logical snapshots remain distinct even when storage is deduplicated.",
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
  "use_when": "Repeated backups reuse stored content."
}
-->

# Document incremental snapshot reference semantics

**Use when.** Repeated backups reuse stored content.

**Problem.** An incremental snapshot can depend on shared stored objects; treating it as an independent full copy can misrepresent its recoverability.

**Practice.** Explain how logical snapshots remain distinct even when storage is deduplicated.

**Example (illustrative).** A second fixture snapshot contains unchanged files without requiring duplicate stored bytes.

**Limits.** Use a disposable backup repository and separate restore destination for destructive or recovery tests. Snapshot existence does not prove application-level recoverability or authorized retention. The illustrative example is not an executed result.

**Result to check.** Inspect both snapshot inventories and their distinct identities.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
