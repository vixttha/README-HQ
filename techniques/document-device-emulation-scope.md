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

**Limits.** Do not claim real-device battery, sensor, hardware or operating-system validation from browser emulation. The example is illustrative, not an executed result.

**Result to check.** Record the exact emulation descriptor and overridden viewport, input and user-agent settings. Run the intended fixture journey and inspect its actual configuration; report physical-device checks as separate evidence.

**Evidence.** [Official Playwright documentation](https://playwright.dev/docs/emulation). Emulation configures selected browser/device characteristics, not a physical device. Live reference; target execution and README adoption remain unverified.
