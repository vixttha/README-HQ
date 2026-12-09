<!-- catalog
{
  "title": "Document differential update fallback expectation",
  "summary": "State whether the selected updater supports incremental packages and how fallback is reported.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "electron-updates",
    "research-expansion",
    "expansion-v016",
    "application"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A desktop updater can choose incremental or complete downloads."
}
-->

# Document differential update fallback expectation

**Use when.** A desktop updater can choose incremental or complete downloads.

**Problem.** Readers interpret a full-download fallback as an update failure.

**Practice.** State whether the selected updater supports incremental packages and how fallback is reported.

**Example (illustrative).** A test update falls back to a complete package when a delta is unavailable.

**Limits.** Use a disposable installation and approved test update feed. Downloaded updates are not installed versions; incremental update support and fallback depend on the updater and artifact format. The example is illustrative, not an executed result.

**Result to check.** Exercise the supported fallback route and verify installed version.

**Evidence.** [Primary research lead](https://www.electronjs.org/docs/latest/api/auto-updater). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
