<!-- catalog
{
  "title": "Document external object retention limitations",
  "summary": "Distinguish preserved Git history from availability of the referenced large-object payload.",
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
  "use_when": "A revision may reference externally stored large objects."
}
-->

# Document external object retention limitations

**Use when.** A revision may reference externally stored large objects.

**Problem.** A Git commit can retain a reference to an external object whose actual bytes are no longer available.

**Practice.** Distinguish preserved Git history from availability of the referenced large-object payload.

**Example (illustrative).** A historical pointer remains while access to its actual payload must be checked.

**Limits.** Confirm retrieval rights and any cost limits first. Do not purge objects or rewrite history to investigate retention; record host-specific limitations separately. The example is illustrative, not an executed result.

**Result to check.** In an authorized disposable checkout at the historical commit, record the pointer's SHA-256 and size, attempt retrieval through the approved host, and compare the bytes with both fields. Record inaccessible objects as unavailable without changing history or deleting storage.

**Evidence.** [GitHub LFS storage and billing](https://docs.github.com/en/repositories/working-with-files/managing-large-files/removing-files-from-git-large-file-storage) — The host manages object retention separately from Git history; [billing and access limits](https://docs.github.com/en/billing/concepts/product-billing/git-lfs) can also prevent retrieval. A retained pointer is not an availability guarantee. Live reference reviewed; target execution and README adoption remain unverified.
