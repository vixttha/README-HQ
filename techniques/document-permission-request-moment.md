<!-- catalog
{
  "title": "Document the permission request moment",
  "summary": "State which user action triggers the request, why it is needed, and what the OS dialog cannot explain by itself.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "mobile"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Mobile features request runtime permissions only when needed."
}
-->

# Document the permission request moment

**Use when.** Mobile features request runtime permissions only when needed.

**Problem.** Mobile features request runtime permissions only when needed. Without a clear explanation, readers can select an incorrect route or misinterpret the result.

**Practice.** State which user action triggers the request, why it is needed, and what the OS dialog cannot explain by itself.

**Example (illustrative).** Scanning a code triggers camera permission rather than requesting it on launch.

**Limits.** Adapt this to the actual target capability and platform; do not assert compatibility, rights or execution that have not been established.

**Result to check.** Start with a fresh test permission state and trigger the feature.

**Evidence.** Primary guidance: [permission documentation](https://developer.android.com/training/permissions/requesting). This is a proposed README adaptation, not an independently observed reader outcome.
