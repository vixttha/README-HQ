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

**Problem.** A backup repository retains successive snapshots. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Show the supported way to compare two exact snapshot identities and interpret additions, changes and removals.

**Example (illustrative).** A fixture comparison identifies a changed document between two backups.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare the actual snapshots and inspect the documented difference.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
