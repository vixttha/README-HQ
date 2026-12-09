<!-- catalog
{
  "title": "Theme-aware images",
  "summary": "Check readability against light and dark backgrounds and provide variants when needed.",
  "tasks": [
    "demo"
  ],
  "tags": [
    "demos",
    "accessibility"
  ],
  "aliases": [
    "dark mode image"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "The same image loses contrast in one of the supported color themes."
}
-->

# Theme-aware images

**Use when.** The same image loses contrast in one of the supported color themes.

**Reader task.** Demos and visuals.

**Problem.** A visual may be unreadable when its foreground and background colors interact poorly with a different theme.

**Practice.** Check readability against light and dark backgrounds and provide variants when needed.

**Example (illustrative).** Offer light and dark product diagrams with the same labels and an accessible fallback.

**Limits.** Inspect actual rendered light and dark themes; use supported variants or a neutral background. Preserve a textual alternative rather than relying on theme detection.

**Result to check.** Open the rendered README in both themes and check contrast and fallback text.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
