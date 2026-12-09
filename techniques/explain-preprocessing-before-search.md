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

**Problem.** A search tool can transform supported inputs before matching. An unexplained boundary makes the reader's next action or interpretation ambiguous.

**Practice.** Identify the optional preprocessor, its role and its supported input/output contract; do not imply native parsing of all formats.

**Example (illustrative).** A configured text extractor supplies searchable text from a fixture document.

**Limits.** Apply only to the behavior actually supported by the target and its selected version. Do not present illustrative values as observed results.

**Result to check.** Verify the extractor and search pipeline against a benign sample.

**Evidence.** [Primary research lead](https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md). Original adaptation proposal; the cited guide or repository informs the practice, not an independent target execution witness.

**Source reconciliation (2026-12-08).** [Preprocessor](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L784). The guide describes preprocessing as a distinct capability; do not assume every file format is natively parsed. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
