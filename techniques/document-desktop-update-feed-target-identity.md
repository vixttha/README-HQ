<!-- catalog
{
  "title": "Document desktop update feed target identity",
  "summary": "Map the update source to the package type and intended release environment.",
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
  "use_when": "A desktop distribution uses different update sources for different package variants."
}
-->

# Document desktop update feed target identity

**Use when.** A desktop distribution uses different update sources for different package variants.

**Problem.** A test build may query the production feed unintentionally.

**Practice.** Map the update source to the package type and intended release environment.

**Example (illustrative).** A test package queries a dedicated staging feed.

**Limits.** Use a disposable installation and approved test update feed. Downloaded updates are not installed versions; incremental update support and fallback depend on the updater and artifact format. The example is illustrative, not an executed result.

**Result to check.** Inspect non-secret updater configuration in the packaged fixture.

**Evidence.** [Primary research lead](https://www.electronjs.org/docs/latest/api/auto-updater). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
