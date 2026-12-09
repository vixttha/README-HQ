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

**Problem.** A tool manages several backup repositories. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the authorized destination and distinguish it from the source paths being protected.

**Example (illustrative).** A fixture backs up a sample directory to a separate disposable repository.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect source and repository identity before creating a backup.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
