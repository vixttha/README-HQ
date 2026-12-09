<!-- catalog
{
  "title": "Document local conflict resolution cache boundary",
  "summary": "State where reuse knowledge exists and its portability limits.",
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
  "use_when": "Resolution history is stored in local repository metadata."
}
-->

# Document local conflict resolution cache boundary

**Use when.** Resolution history is stored in local repository metadata.

**Problem.** A fresh clone does not have previous local knowledge.

**Practice.** State where reuse knowledge exists and its portability limits.

**Example (illustrative).** A fresh clone repeats a conflict without the old cache.

**Limits.** Recorded resolutions are local unless explicitly transferred and reviewed. Inspect the resulting diff and staged state; a reused resolution may no longer fit changed context. The example is illustrative, not an executed result.

**Result to check.** In two disposable clones of the same fixture history, record a resolution in only one clone and repeat the conflict with reuse enabled in both. Compare whether the resolution is reused and record the local cache retention policy; do not assume commit equality implies cache equality.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-rerere/2.39.0) — Commands: gc; discussion. The manual describes remembered conflict resolutions and configurable pruning; it does not establish automatic portability between clones. This supports the underlying mechanism, not an observed README adoption or executed target result; the technique remains unverified.
