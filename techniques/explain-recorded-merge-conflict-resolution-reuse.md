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

**Result to check.** Repeat a known conflict in a disposable fixture with reuse enabled, compare the resulting file and index to the expected resolution, and run the regression. Record a missed or incorrect reuse as such.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-rerere/2.39.0) — Description and discussion. When enabled, rerere can apply a previously recorded manual resolution to a recurring conflict. Mechanism inspected; README adoption and target execution remain unverified.
