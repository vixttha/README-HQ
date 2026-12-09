<!-- catalog
{
  "title": "Distinguish development desktop runtime from packaged launch",
  "summary": "State which services and assets are bundled versus development-only.",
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
  "use_when": "A desktop app is run through a development command and a packaged executable."
}
-->

# Distinguish development desktop runtime from packaged launch

**Use when.** A desktop app is run through a development command and a packaged executable.

**Problem.** The dev route depends on a local server unavailable in the distributed app.

**Practice.** State which services and assets are bundled versus development-only.

**Example (illustrative).** The development command starts a local asset server; the packaged fixture loads bundled assets.

**Limits.** Use the supported Electron release, OS, architecture and packaging tool. A development-server run does not establish that packaged resources, installation integration or signing work. The example is illustrative, not an executed result.

**Result to check.** Launch the packaged app without the development server.

**Evidence.** [Primary research lead](https://www.electronjs.org/docs/latest/tutorial/tutorial-packaging). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
