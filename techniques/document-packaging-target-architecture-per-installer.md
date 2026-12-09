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

**Limits.** Use the supported Electron release, OS, architecture and packaging tool. A development-server run does not establish that packaged resources, installation integration or signing work. The example is illustrative, not an executed result.

**Result to check.** Inspect packaged executable architecture and run on the supported test platform.

**Evidence.** [Primary research lead](https://www.electronjs.org/docs/latest/tutorial/tutorial-packaging). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
