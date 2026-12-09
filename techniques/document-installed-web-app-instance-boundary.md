<!-- catalog
{
  "title": "Document installed web app instance boundaries",
  "summary": "Name the browser/profile/origin context used by the app and explain when another installation will not share state.",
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
  "use_when": "Browser-installed apps have separate local storage contexts."
}
-->

# Document installed web app instance boundaries

**Use when.** Browser-installed apps have separate local storage contexts.

**Problem.** Browser-installed apps have separate local storage contexts. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** Name the browser/profile/origin context used by the app and explain when another installation will not share state.

**Example (illustrative).** Installing from another browser creates a separate local instance.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Create two disposable profiles and observe whether their saved state is shared.

**Evidence.** Primary guidance: [install documentation](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Installing). This is a proposed README adaptation, not an independently observed reader outcome.
