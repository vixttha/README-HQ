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

**Limits.** Use synthetic accounts and disposable browser state. Redact sensitive trace or screenshot contents; emulation and retries do not establish coverage of physical devices or first-attempt reliability. The illustrative example is not an executed result.

**Result to check.** Inspect the launch configuration and actual recorded browser identity.

**Evidence.** [Primary research lead](https://playwright.dev/docs/test-projects). Proposed documentation adaptation, not an independently executed target check.
