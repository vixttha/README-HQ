<!-- catalog
{
  "title": "Document selective restore path mapping",
  "summary": "Name how snapshot-relative paths map to the destination and avoid assuming the original absolute path is used.",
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
  "use_when": "A backup tool can restore a subtree or selected file."
}
-->

# Document selective restore path mapping

**Use when.** A backup tool can restore a subtree or selected file.

**Problem.** Restoring selected paths to the wrong destination can overwrite existing files or omit expected directory structure.

**Practice.** Name how snapshot-relative paths map to the destination and avoid assuming the original absolute path is used.

**Example (illustrative).** A selected fixture subfolder restores beneath a dedicated temporary destination.

**Limits.** Use a disposable backup repository and separate restore destination for destructive or recovery tests. Snapshot existence does not prove application-level recoverability or authorized retention. The illustrative example is not an executed result.

**Result to check.** Restore a selected synthetic subdirectory into a fresh temporary destination and inspect actual paths, including excluded files.

**Evidence.** [Primary research lead](https://github.com/restic/restic/blob/master/doc/050_restore.rst). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [Selective restoration](https://github.com/restic/restic/blob/57c046da833dc5e0f2215ade845ea54155c82b2c/doc/050_restore.rst#L44-L59). The guide demonstrates include/exclude filters and a separate restore target; path interpretation depends on snapshot context. This establishes source context only; the target check has not been executed.
