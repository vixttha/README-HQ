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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Compare disposable clones.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-rerere). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
