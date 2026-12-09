<!-- catalog
{
  "title": "Separate offline fallback route from cached successful response",
  "summary": "Describe which route is shown when requested content is unavailable.",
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
  "use_when": "A fetch strategy may return a dedicated offline page."
}
-->

# Separate offline fallback route from cached successful response

**Use when.** A fetch strategy may return a dedicated offline page.

**Problem.** A fallback page may be mistaken for successful retrieval of the requested resource.

**Practice.** Describe which route is shown when requested content is unavailable.

**Example (illustrative).** An uncached article opens the offline fallback.

**Limits.** Use a supported secure context and browser profile. Registration, activation, control and cache lifetime are distinct; exercise a disposable origin and preserve user data when testing updates. The example is illustrative, not an executed result.

**Result to check.** Disable networking and request cached and uncached fixtures.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
