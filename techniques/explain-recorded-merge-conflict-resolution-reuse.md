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

**Limits.** Recorded resolutions are local unless explicitly transferred and reviewed. Inspect the resulting diff and staged state; a reused resolution may no longer fit changed context. The example is illustrative, not an executed result.

**Result to check.** Inspect the reused resolution and run tests.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-rerere). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
