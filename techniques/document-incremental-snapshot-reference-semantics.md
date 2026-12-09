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

**Problem.** Repeated backups reuse stored content. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain how logical snapshots remain distinct even when storage is deduplicated.

**Example (illustrative).** A second fixture snapshot contains unchanged files without requiring duplicate stored bytes.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect both snapshot inventories and their distinct identities.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
