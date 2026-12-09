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

**Limits.** Previously cached or already materialized assets can obscure whether selection worked. Use a fresh disposable checkout, record relevant filters, and do not infer support for tasks outside the chosen subset. The example is illustrative, not an executed result.

**Result to check.** In a fresh authorized fixture, use the documented include/exclude route, for example `git lfs pull --include='previews/**' --exclude='weights/**'`. Confirm preview bytes match their pointers, record unavailable assets separately, and run only the task whose required files are present.

**Evidence.** [Git LFS pull manual: include and exclude](https://github.com/git-lfs/git-lfs/blob/main/docs/man/git-lfs-pull.adoc) — Path inclusion and exclusion settings can restrict which objects are fetched and checked out. Live reference reviewed; target execution and README adoption remain unverified.
