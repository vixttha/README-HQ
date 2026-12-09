<!-- catalog
{
  "title": "Check keyboard navigation on the rendered README",
  "summary": "Use the keyboard on the published view to reach the primary links and any collapsible controls.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "verification",
    "publication"
  ],
  "aliases": [
    "readme keyboard accessibility"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "The rendered README has links or controls that readers navigate by keyboard."
}
-->

# Check keyboard navigation on the rendered README

**Use when.** The rendered README has links or controls that readers navigate by keyboard.

**Reader task.** Verification and trust.

**Problem.** A link or interactive control that works with a pointer can remain unreachable or unclear to keyboard users.

**Practice.** Use the keyboard on the published view to reach the primary links and any collapsible controls. Check for visible focus and an order that follows the content. W3C includes these in its preliminary accessibility checks.

**Example (illustrative).** Tab from the README navigation links to the collapsible example and activate it with the keyboard.

**Limits.** Inspect the actual published host and supported controls, including focus visibility and order. A keyboard smoke check is not a complete accessibility-conformance audit.

**Result to check.** Focus follows the reading order and the controls can be operated without a pointer.

**Evidence.** Research reference. Run the reader check on the target project before relying on the documented outcome.

**Research references.** [W3C accessibility checking guide](https://www.w3.org/WAI/test-evaluate/preliminary/)
