<!-- catalog
{
  "title": "Differentiate installed worker from controlling worker",
  "summary": "Explain the transition required before its behavior becomes observable.",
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
  "use_when": "A worker has been registered but may not control the current page."
}
-->

# Differentiate installed worker from controlling worker

**Use when.** A worker has been registered but may not control the current page.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Explain the transition required before its behavior becomes observable.

**Example (illustrative).** The first visit installs a worker while a later visit is controlled.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the controller before and after the transition.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
