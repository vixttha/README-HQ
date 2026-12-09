<!-- catalog
{
  "title": "Identify Git LFS pointer versus asset bytes",
  "summary": "Explain how to recognize the pointer and retrieve the authorized actual object.",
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
  "use_when": "A tracked large asset may be represented by a pointer file."
}
-->

# Identify Git LFS pointer versus asset bytes

**Use when.** A tracked large asset may be represented by a pointer file.

**Problem.** A Git LFS pointer is metadata identifying an external object, not the model, image or other asset itself.

**Practice.** Explain how to recognize the pointer and retrieve the authorized actual object.

**Example (illustrative).** A model asset pointer is not a runnable model file.

**Limits.** A pointer is not the payload. Do not publish restricted assets, retrieve without authorization, or assume an ordinary Git object ID is the LFS payload digest. The example is illustrative, not an executed result.

**Result to check.** Read the committed pointer using `git show HEAD:path/to/asset`, then compare its SHA-256 and size with the retrieved file in the authorized checkout. Do not treat a nonempty pointer file as a usable asset.

**Evidence.** [GitHub LFS pointer file format](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage#pointer-file-format) — The pointer records a specification identifier, content digest and size; the actual payload is stored separately. Live reference reviewed; target execution and README adoption remain unverified.
