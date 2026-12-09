<!-- catalog
{
  "title": "Describe incorrect remembered resolution recovery",
  "summary": "Document the supported route for discarding that remembered resolution and resolving afresh.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "git-rerere",
    "research-expansion",
    "expansion-v0110",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A previously recorded conflict resolution no longer applies."
}
-->

# Describe incorrect remembered resolution recovery

**Use when.** A previously recorded conflict resolution no longer applies.

**Problem.** Readers keep accepting an obsolete fix.

**Practice.** Document the supported route for discarding that remembered resolution and resolving afresh.

**Example (illustrative).** A changed fixture requires a different resolution.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Verify the new resolution rather than reusing the stale one.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-rerere). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
