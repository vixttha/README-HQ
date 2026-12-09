<!-- catalog
{
  "title": "Distinguish packaged application from platform installer",
  "summary": "Label runnable unpacked builds separately from platform-specific installers.",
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
  "use_when": "A desktop build produces an application directory and distributable installer."
}
-->

# Distinguish packaged application from platform installer

**Use when.** A desktop build produces an application directory and distributable installer.

**Problem.** Readers download the unpackaged directory expecting installation integration.

**Practice.** Label runnable unpacked builds separately from platform-specific installers.

**Example (illustrative).** A test application directory is for development; the installer creates normal launch integration.

**Limits.** Use the supported Electron release, OS, architecture and packaging tool. A development-server run does not establish that packaged resources, installation integration or signing work. The example is illustrative, not an executed result.

**Result to check.** Inspect artifact contents and exercise the supported install route.

**Evidence.** [Primary research lead](https://www.electronjs.org/docs/latest/tutorial/tutorial-packaging). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
