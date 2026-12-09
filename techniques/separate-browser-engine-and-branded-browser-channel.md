<!-- catalog
{
  "title": "Separate browser engine and branded browser channel",
  "summary": "Name the tested engine or channel explicitly and avoid extending one result to every browser.",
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
  "use_when": "A browser runner can target engines or specific browser channels."
}
-->

# Separate browser engine and branded browser channel

**Use when.** A browser runner can target engines or specific browser channels.

**Problem.** A result from a browser engine is not automatically evidence for every branded browser distribution using it.

**Practice.** Name the tested engine or channel explicitly and avoid extending one result to every browser.

**Example (illustrative).** A Chromium fixture run is distinguished from a separately selected branded browser channel.

**Limits.** A browser engine result does not establish every branded channel or version works. Do not report unavailable channels as tested. The example is illustrative, not an executed result.

**Result to check.** Record browserName, configured channel and installed version where available. Run the representative fixture journey in each declared project and report results by exact target instead of grouping all Chromium-based browsers together.

**Evidence.** [Official Playwright documentation](https://playwright.dev/docs/browsers). Bundled browser engines and selected branded browser channels are distinct test targets. Live reference; target execution and README adoption remain unverified.
