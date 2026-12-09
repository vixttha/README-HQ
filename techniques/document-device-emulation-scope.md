<!-- catalog
{
  "title": "Document device emulation scope",
  "summary": "State what is emulated and distinguish it from execution on physical mobile hardware.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "browser-testing",
    "research-expansion",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A browser test emulates device characteristics."
}
-->

# Document device emulation scope

**Use when.** A browser test emulates device characteristics.

**Problem.** A browser test emulates device characteristics. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State what is emulated and distinguish it from execution on physical mobile hardware.

**Example (illustrative).** A desktop browser emulates a viewport and touch input without proving physical-device behavior.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect the emulation settings and label the evidence accordingly.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
