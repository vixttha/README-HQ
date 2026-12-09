<!-- catalog
{
  "title": "Document database-level versus cluster-level backup scope",
  "summary": "State whether roles, tablespaces and other global objects are included or need a separate supported backup.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "postgresql",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A backup may omit global cluster objects."
}
-->

# Document database-level versus cluster-level backup scope

**Use when.** A backup may omit global cluster objects.

**Problem.** A backup may omit global cluster objects. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State whether roles, tablespaces and other global objects are included or need a separate supported backup.

**Example (illustrative).** A per-database dump does not imply all cluster configuration is retained.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the backup contents and restore the required fixture objects.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
