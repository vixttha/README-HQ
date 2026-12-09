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

**Problem.** Choosing the newest snapshot by time alone can select the wrong host, path set or backup group.

**Practice.** Explain the supported selection by snapshot identity, host, paths or tags rather than assuming latest is correct.

**Example (illustrative).** A reader selects a snapshot matching the intended fixture host and path.

**Limits.** Use a disposable backup repository and separate restore destination for destructive or recovery tests. Snapshot existence does not prove application-level recoverability or authorized retention. The illustrative example is not an executed result.

**Result to check.** Create synthetic snapshots from two distinct host/path labels, choose the documented selection and inspect the selected identity before restoring.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Restoring from a snapshot](https://github.com/restic/restic/blob/57c046da833dc5e0f2215ade845ea54155c82b2c/doc/050_restore.rst#L26-L36). The guide shows exact snapshot identity and host/path selection; latest alone may select the wrong group. This establishes source context only; the target check has not been executed.
