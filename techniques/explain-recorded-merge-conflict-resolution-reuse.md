<!-- catalog
{
  "title": "Explain recorded merge conflict resolution reuse",
  "summary": "Describe optional reuse of recorded resolutions and review requirements.",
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
  "use_when": "Similar conflicts recur across maintenance branches."
}
-->

# Explain recorded merge conflict resolution reuse

**Use when.** Similar conflicts recur across maintenance branches.

**Problem.** Contributors repeatedly resolve identical conflicts.

**Practice.** Describe optional reuse of recorded resolutions and review requirements.

**Example (illustrative).** A previously resolved test conflict reappears.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the reused resolution and run tests.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-rerere). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
