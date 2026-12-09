<!-- catalog
{
  "title": "Differentiate installed worker from controlling worker",
  "summary": "Explain the transition required before its behavior becomes observable.",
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
  "use_when": "A worker has been registered but may not control the current page."
}
-->

# Differentiate installed worker from controlling worker

**Use when.** A worker has been registered but may not control the current page.

**Problem.** A newly installed worker may not intercept the current page, making an offline test appear to fail.

**Practice.** Explain the transition required before its behavior becomes observable.

**Example (illustrative).** The first visit installs a worker while a later visit is controlled.

**Limits.** Use a supported secure context and browser profile. Registration, activation, control and cache lifetime are distinct; exercise a disposable origin and preserve user data when testing updates. The example is illustrative, not an executed result.

**Result to check.** Inspect the controller before and after the transition.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
