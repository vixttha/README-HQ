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

**Problem.** A repository consistency check can pass while restored application data is unusable or incomplete.

**Practice.** Explain that repository integrity and actual application-level restoration are different outcomes.

**Example (illustrative).** A repository check succeeds but the restored fixture still requires its application data validation.

**Limits.** Use a disposable backup repository and separate restore destination for destructive or recovery tests. Snapshot existence does not prove application-level recoverability or authorized retention. The illustrative example is not an executed result.

**Result to check.** Run repository integrity inspection and independently restore a known disposable application fixture; compare its functional result with expected data.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Checking integrity and consistency](https://github.com/restic/restic/blob/57c046da833dc5e0f2215ade845ea54155c82b2c/doc/045_working_with_repos.rst#L410). The repository check covers backup storage consistency; the application-level check is an additional target-specific step. This establishes source context only; the target check has not been executed.
