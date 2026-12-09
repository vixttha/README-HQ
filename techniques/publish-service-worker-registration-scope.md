<!-- catalog
{
  "title": "Publish service worker registration scope",
  "summary": "List registration scope and intended controlled pages.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "service-worker",
    "research-expansion",
    "expansion-v019"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A browser worker controls only selected routes."
}
-->

# Publish service worker registration scope

**Use when.** A browser worker controls only selected routes.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** List registration scope and intended controlled pages.

**Example (illustrative).** A worker controls the app subdirectory rather than the whole site.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect registration scope in browser tools.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
