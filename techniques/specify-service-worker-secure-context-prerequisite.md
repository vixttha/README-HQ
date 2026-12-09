<!-- catalog
{
  "title": "Specify service worker secure context prerequisite",
  "summary": "Explain the permitted development and deployment origins.",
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
  "use_when": "A browser feature requires a supported secure context."
}
-->

# Specify service worker secure context prerequisite

**Use when.** A browser feature requires a supported secure context.

**Problem.** An unsupported insecure origin may not expose service worker registration.

**Practice.** Explain the permitted development and deployment origins.

**Example (illustrative).** The test uses localhost while deployment uses HTTPS.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Check feature availability in each intended context.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API/Using_Service_Workers). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
