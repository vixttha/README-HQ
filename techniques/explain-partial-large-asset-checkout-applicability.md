<!-- catalog
{
  "title": "Explain partial large-asset checkout applicability",
  "summary": "Describe supported selective object retrieval and which tasks require the remaining files.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "git-dependencies",
    "research-expansion",
    "git",
    "github"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A reader needs only a subset of large assets."
}
-->

# Explain partial large-asset checkout applicability

**Use when.** A reader needs only a subset of large assets.

**Problem.** Fetching only selected large objects may leave runtime dependencies unavailable for features outside the chosen subset.

**Practice.** Describe supported selective object retrieval and which tasks require the remaining files.

**Example (illustrative).** A documentation task needs preview assets but not the full model weights.

**Limits.** Inspect exact parent and dependency refs and authorized object access. Test initialization or fetch in an isolated checkout; do not advance a dependency pin when the reader only intends to materialize it. The illustrative example is not an executed result.

**Result to check.** Inspect selected objects and verify the supported documentation task.

**Evidence.** [Primary research lead](https://git-scm.com/docs/gitsubmodules). Proposed documentation adaptation, not an independently executed target check.
