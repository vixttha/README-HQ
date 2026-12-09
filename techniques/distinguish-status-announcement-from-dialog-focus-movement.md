<!-- catalog
{
  "title": "Distinguish status announcement from dialog focus movement",
  "summary": "Document whether feedback preserves focus or opens an interactive dialog.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "wcag-status",
    "research-expansion",
    "expansion-v018",
    "accessibility",
    "a11y"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An interface provides nonblocking progress feedback."
}
-->

# Distinguish status announcement from dialog focus movement

**Use when.** An interface provides nonblocking progress feedback.

**Problem.** Readers expect focus to jump to every update.

**Practice.** Document whether feedback preserves focus or opens an interactive dialog.

**Example (illustrative).** A save status is announced while focus stays on its button.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Verify focus and announcement independently.

**Evidence.** [Primary research lead](https://www.w3.org/WAI/WCAG21/Understanding/status-messages.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
