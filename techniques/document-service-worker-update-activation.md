<!-- catalog
{
  "title": "Document service worker update activation",
  "summary": "Explain the supported path for recognizing and activating a new version; avoid indiscriminate cache deletion.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "pwa"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A new web build may coexist with an older active worker."
}
-->

# Document service worker update activation

**Use when.** A new web build may coexist with an older active worker.

**Problem.** A new web build may coexist with an older active worker. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Explain the supported path for recognizing and activating a new version; avoid indiscriminate cache deletion.

**Example (illustrative).** A reader finishes an active session before following the app's supported update route.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Serve two fixture versions and check the active version before and after activation.

**Evidence.** Primary guidance: [cache documentation](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Caching). This is a proposed README adaptation, not an independently observed reader outcome.
