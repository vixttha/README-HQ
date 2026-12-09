<!-- catalog
{
  "title": "Explain binary detection boundaries",
  "summary": "Describe the detection criterion or documented behavior and the supported binary search mode, if any.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "cli-search",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "observed",
  "status": "active",
  "use_when": "A search tool treats binary content differently from text."
}
-->

# Explain binary detection boundaries

**Use when.** A search tool treats binary content differently from text.

**Problem.** A NUL byte can cause directory searches to stop early, even if later bytes would match.

**Practice.** Describe the detection criterion or documented behavior and the supported binary search mode, if any.

**Example (illustrative).** A fixture containing a NUL byte is handled differently from a plain text fixture.

**Limits.** Text mode may expose control bytes or consume substantial memory; do not dump arbitrary binary contents to a terminal. The example and proposed check are not target execution evidence.

**Result to check.** Create a small fixture containing NUL and a later marker; compare recursive, explicit-file and --binary searches and capture any warning.

**Evidence.** [Inspected pinned source documentation](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L725-L767). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** The guide distinguishes default recursive filtering, binary mode and text mode; directly named binary files do not follow the same default as recursive traversal. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document input encoding selection](document-input-encoding-selection.md). Binary classification is distinct from selecting a character encoding.
