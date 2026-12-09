<!-- catalog
{
  "title": "Distinguish backup repository integrity from restored application readiness",
  "summary": "Explain that repository integrity and actual application-level restoration are different outcomes.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "backup-systems",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A backup repository passes an internal check."
}
-->

# Distinguish backup repository integrity from restored application readiness

**Use when.** A backup repository passes an internal check.

**Problem.** A backup repository passes an internal check. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain that repository integrity and actual application-level restoration are different outcomes.

**Example (illustrative).** A repository check succeeds but the restored fixture still requires its application data validation.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Run both relevant checks against disposable data.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.
