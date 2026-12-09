<!-- catalog
{
  "title": "Show keyboard focus visibility under fixed overlays",
  "summary": "Document a keyboard test for controls near viewport boundaries.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "wcag-focus",
    "research-expansion",
    "expansion-v018",
    "accessibility",
    "a11y"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A UI contains sticky headers or footers."
}
-->

# Show keyboard focus visibility under fixed overlays

**Use when.** A UI contains sticky headers or footers.

**Problem.** Screenshots omit focused controls hidden by overlays.

**Practice.** Document a keyboard test for controls near viewport boundaries.

**Example (illustrative).** Tab to a bottom action beneath a sticky footer.

**Limits.** Test the actual keyboard sequence, zoom level and viewport with fixed overlays. One screenshot does not establish that focus is visible throughout the supported interaction. The example is illustrative, not an executed result.

**Result to check.** Verify the focused control remains visible.

**Evidence.** [Primary research lead](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured-enhanced). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
