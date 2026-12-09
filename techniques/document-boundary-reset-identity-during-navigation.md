<!-- catalog
{
  "title": "Document boundary reset identity during navigation",
  "summary": "Describe when navigation resets the boundary to new content identity.",
  "tasks": [
    "handoff",
    "quickstart",
    "verification",
    "first-result"
  ],
  "tags": [
    "react-suspense",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A loading boundary is reused across routes."
}
-->

# Document boundary reset identity during navigation

**Use when.** A loading boundary is reused across routes.

**Problem.** Reusing a boundary across unrelated records can leave old content visible during navigation.

**Practice.** Describe when navigation resets the boundary to new content identity.

**Example (illustrative).** Changing a record route resets its details boundary.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Navigate between two delayed fixtures.

**Evidence.** [Primary research lead](https://react.dev/reference/react/Suspense). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
