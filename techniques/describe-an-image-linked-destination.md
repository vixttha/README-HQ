<!-- catalog
{
  "title": "Describe an image-linked destination",
  "summary": "Give the link an accessible name describing its destination or action rather than only the picture.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "accessibility",
    "research-expansion",
    "a11y"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An image also serves as a navigation link."
}
-->

# Describe an image-linked destination

**Use when.** An image also serves as a navigation link.

**Problem.** A linked graphic can expose a vague accessible name that does not tell the reader where activation leads.

**Practice.** Give the link an accessible name describing its destination or action rather than only the picture.

**Example (illustrative).** A linked package icon has the accessible destination label package documentation.

**Limits.** If adjacent text supplies the same accessible name, avoid duplicating it. Verify the host's rendering rather than assuming Markdown syntax gives the intended result. The example is illustrative, not an executed result.

**Result to check.** Inspect the rendered link's accessible name and destination for a synthetic image-only link; verify a keyboard user can identify its purpose before activation.

**Evidence.** [WCAG 2.2 dated recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/#non-text-content). A functional image needs a text alternative that conveys its role; link purpose is a separate requirement. Fixed dated recommendation inspected; target execution and README adoption remain unverified.
