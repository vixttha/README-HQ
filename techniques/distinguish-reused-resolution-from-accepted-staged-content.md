<!-- catalog
{
  "title": "Distinguish reused resolution from accepted staged content",
  "summary": "Document review of working-tree and index state before committing.",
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
  "use_when": "A conflict tool may reuse a prior resolution."
}
-->

# Distinguish reused resolution from accepted staged content

**Use when.** A conflict tool may reuse a prior resolution.

**Problem.** A reused result is assumed correct automatically.

**Practice.** Document review of working-tree and index state before committing.

**Example (illustrative).** A fixture conflict receives a remembered resolution.

**Limits.** Recorded resolutions are local unless explicitly transferred and reviewed. Inspect the resulting diff and staged state; a reused resolution may no longer fit changed context. The example is illustrative, not an executed result.

**Result to check.** Inspect the diff and staging state.

**Evidence.** [Primary research lead](https://git-scm.com/docs/git-rerere). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
