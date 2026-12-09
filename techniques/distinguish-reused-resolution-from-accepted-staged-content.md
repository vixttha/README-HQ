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

**Result to check.** After a repeated conflict in a disposable checkout, inspect `git status`, `git diff`, `git diff --cached` and any unresolved index entries. Check the configured autoupdate behavior and run the relevant test before accepting the resolution.

**Evidence.** [Git manual, version-specific edition](https://git-scm.com/docs/git-rerere/2.39.0) — Discussion: final review. The described reuse operation writes a working-tree result; the manual calls for review and staging rather than assuming acceptance. This supports the underlying mechanism, not an observed README adoption or executed target result; the technique remains unverified.
