<!-- catalog
{
  "title": "Document desktop update check versus installation state",
  "summary": "Show the distinct checking, downloaded and installed states as reported by the actual app.",
  "tasks": [
    "handoff",
    "quickstart"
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
  "use_when": "An automatic updater downloads a release before applying it."
}
-->

# Document desktop update check versus installation state

**Use when.** An automatic updater downloads a release before applying it.

**Problem.** Readers assume a downloaded update is already the running version.

**Practice.** Show the distinct checking, downloaded and installed states as reported by the actual app.

**Example (illustrative).** The fixture remains on its old version until the documented restart step.

**Limits.** Use a disposable installation and approved test update feed. Downloaded updates are not installed versions; incremental update support and fallback depend on the updater and artifact format. The example is illustrative, not an executed result.

**Result to check.** Observe an update in a disposable installation and inspect the running version before and after restart.

**Evidence.** [Primary research lead](https://www.electronjs.org/docs/latest/api/auto-updater). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
