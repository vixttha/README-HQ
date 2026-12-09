<!-- catalog
{
  "title": "Document input encoding selection",
  "summary": "Identify supported automatic detection and explicit encoding overrides; use an example with known encoding.",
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
  "use_when": "A tool reads text that may use different encodings."
}
-->

# Document input encoding selection

**Use when.** A tool reads text that may use different encodings.

**Problem.** A visually identical string can use different bytes, so a correct query may miss an encoded file.

**Practice.** Identify supported automatic detection and explicit encoding overrides; use an example with known encoding.

**Example (illustrative).** A UTF-16 fixture is read using the documented encoding option when necessary.

**Limits.** BOM detection is not universal encoding identification; replacement of invalid data and explicit overrides can change matches. The example and proposed check are not target execution evidence.

**Result to check.** Create harmless UTF-8 and UTF-16 fixtures, including a BOM-free file, and compare automatic and explicitly selected encodings against a known non-ASCII string.

**Evidence.** [Inspected pinned source documentation](https://github.com/BurntSushi/ripgrep/blob/3e85c6c148fdce38a99ceeb9d2780dc7b03b4a4f/GUIDE.md#L643-L680). Original documentation adaptation; target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** Automatic mode recognizes UTF-16 BOMs; explicit encoding supports transcoding, while none disables encoding processing. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [explain binary detection boundaries](explain-binary-detection-boundaries.md). Text decoding is separate from binary detection during search.
