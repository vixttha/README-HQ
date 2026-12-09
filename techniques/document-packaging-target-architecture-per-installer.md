<!-- catalog
{
  "title": "Document packaging target architecture per installer",
  "summary": "Associate each installer with its actual target platform and architecture.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "electron-packaging",
    "research-expansion",
    "expansion-v016",
    "application"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A desktop release emits different installers for CPU architectures."
}
-->

# Document packaging target architecture per installer

**Use when.** A desktop release emits different installers for CPU architectures.

**Problem.** An installer filename is insufficiently clear for readers choosing a download.

**Practice.** Associate each installer with its actual target platform and architecture.

**Example (illustrative).** A macOS ARM package is identified separately from an x64 build.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect packaged executable architecture and run on the supported test platform.

**Evidence.** [Primary research lead](https://www.electronjs.org/docs/latest/tutorial/tutorial-packaging). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
