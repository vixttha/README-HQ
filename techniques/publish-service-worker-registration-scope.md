<!-- catalog
{
  "title": "Publish service worker registration scope",
  "summary": "List registration scope and intended controlled pages.",
  "tasks": [
    "handoff",
    "quickstart",
    "first-result"
  ],
  "tags": [
    "service-worker",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A browser worker controls only selected routes."
}
-->

# Publish service worker registration scope

**Use when.** A browser worker controls only selected routes.

**Problem.** Pages outside a worker's registered scope may not support the documented offline feature.

**Practice.** List registration scope and intended controlled pages.

**Example (illustrative).** A worker controls the app subdirectory rather than the whole site.

**Limits.** Use a supported secure context and browser profile. Registration, activation, control and cache lifetime are distinct; exercise a disposable origin and preserve user data when testing updates. The example is illustrative, not an executed result.

**Result to check.** Inspect registration scope in browser tools.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
