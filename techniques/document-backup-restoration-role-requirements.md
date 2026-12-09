<!-- catalog
{
  "title": "Document backup restoration role requirements",
  "summary": "State the actual required role and explain whether ownership restoration is applicable.",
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
  "use_when": "A restore creates objects with ownership or privilege requirements."
}
-->

# Document backup restoration role requirements

**Use when.** A restore creates objects with ownership or privilege requirements.

**Problem.** A restore creates objects with ownership or privilege requirements. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the actual required role and explain whether ownership restoration is applicable.

**Example (illustrative).** A cluster-level restore needs authorized privileges not required by a read-only inspection.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Test with an authorized temporary destination and inspect object ownership.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
