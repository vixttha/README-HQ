<!-- catalog
{
  "title": "Document reproducible regression search endpoints",
  "summary": "Record a demonstrably working and failing revision and the exact predicate.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "git-bisect",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A regression search requires known boundaries."
}
-->

# Document reproducible regression search endpoints

**Use when.** A regression search requires known boundaries.

**Problem.** An unknown starting state leads to misleading results.

**Practice.** Record a demonstrably working and failing revision and the exact predicate.

**Example (illustrative).** A test passes at release A and fails at release B.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run the same predicate on both endpoints.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-bisect). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
