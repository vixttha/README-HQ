<!-- catalog
{
  "title": "Distinguish stale content transition from blank loading state",
  "summary": "Explain how users recognize that displayed results are being refreshed.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "react-suspense",
    "research-expansion",
    "expansion-v019"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A UI preserves existing content during updates."
}
-->

# Distinguish stale content transition from blank loading state

**Use when.** A UI preserves existing content during updates.

**Problem.** Readers may misinterpret this behavior when its contract is not stated.

**Practice.** Explain how users recognize that displayed results are being refreshed.

**Example (illustrative).** Prior search results remain visible while new results load.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Change the query and inspect pending and resolved views.

**Evidence.** [Primary research lead](https://react.dev/reference/react/Suspense). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
