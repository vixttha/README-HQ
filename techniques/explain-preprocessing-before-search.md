<!-- catalog
{
  "title": "Explain preprocessing before search",
  "summary": "Identify the optional preprocessor, its role and its supported input/output contract; do not imply native parsing of all formats.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "cli-search",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A search tool can transform supported inputs before matching."
}
-->

# Explain preprocessing before search

**Use when.** A search tool can transform supported inputs before matching.

**Problem.** A result from extracted text can be mistaken for a search of native document bytes.

**Practice.** Identify the optional preprocessor, its role and its supported input/output contract; do not imply native parsing of all formats.

**Example (illustrative).** A configured text extractor supplies searchable text from a fixture document.

**Limits.** Preprocessing executes external code; use only an authorized trusted extractor and do not promise original-file offsets or native parsing. The example and proposed check are not target execution evidence.

**Result to check.** Use a trusted local identity or normalization script and a benign fixture; compare its stdout with the matches from --pre.

**Evidence.** [Inspected pinned source documentation](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L825-L837). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** The preprocessor interface receives the file path as an argument and its contents on standard input; the external command supplies searchable output. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document input encoding selection](document-input-encoding-selection.md). External transformation differs from built-in decoding.
