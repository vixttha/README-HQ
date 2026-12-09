<!-- catalog
{
  "title": "Document source order tie resolution",
  "summary": "Explain when later declarations win.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "css-cascade",
    "research-expansion",
    "expansion-v019",
    "web-app",
    "javascript"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Equally ranked style rules target the same element."
}
-->

# Document source order tie resolution

**Use when.** Equally ranked style rules target the same element.

**Problem.** Otherwise equally ranked rules can produce different styles after an import-order change.

**Practice.** Explain when later declarations win.

**Example (illustrative).** Two equal selectors set a sample margin.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Swap their order and inspect computed margin.

**Evidence.** [Primary research lead](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Cascade/Introduction). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
