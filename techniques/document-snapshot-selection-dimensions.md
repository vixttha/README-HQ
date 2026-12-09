<!-- catalog
{
  "title": "Document snapshot selection dimensions",
  "summary": "Explain the supported selection by snapshot identity, host, paths or tags rather than assuming latest is correct.",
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
  "use_when": "A backup repository contains snapshots from multiple sources."
}
-->

# Document snapshot selection dimensions

**Use when.** A backup repository contains snapshots from multiple sources.

**Problem.** A backup repository contains snapshots from multiple sources. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain the supported selection by snapshot identity, host, paths or tags rather than assuming latest is correct.

**Example (illustrative).** A reader selects a snapshot matching the intended fixture host and path.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the snapshot list and confirm the chosen identity.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
