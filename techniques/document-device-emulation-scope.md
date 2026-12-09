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

**Problem.** An emulated viewport or device profile does not reproduce every physical device behavior.

**Practice.** State what is emulated and distinguish it from execution on physical mobile hardware.

**Example (illustrative).** A desktop browser emulates a viewport and touch input without proving physical-device behavior.

**Limits.** Use synthetic accounts and disposable browser state. Redact sensitive trace or screenshot contents; emulation and retries do not establish coverage of physical devices or first-attempt reliability. The illustrative example is not an executed result.

**Result to check.** Inspect the emulation settings and label the evidence accordingly.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
