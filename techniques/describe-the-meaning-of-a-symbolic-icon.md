<!-- catalog
{
  "title": "Describe the meaning of a symbolic icon",
  "summary": "Provide a text label stating the icon's meaning; do not rely on familiarity with its shape.",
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
  "use_when": "A symbol carries a task-critical status or action."
}
-->

# Describe the meaning of a symbolic icon

**Use when.** A symbol carries a task-critical status or action.

**Problem.** A symbol may mean different actions or states across interfaces and readers.

**Practice.** Provide a text label stating the icon's meaning; do not rely on familiarity with its shape.

**Example (illustrative).** A lock icon is labeled read-only access.

**Limits.** Do not invent a control label or use decorative alt text for a meaningful action; distinguish a state icon from an interactive control. The example is illustrative, not an executed result.

**Result to check.** Inspect the actual icon label and accessible name in a disposable view. Ask a reader to identify its purpose using the README's text alone; compare the described function with the harmless fixture action.

**Evidence.** [Google developer documentation style guide](https://developers.google.com/style/accessibility). Use an actual control name or meaningful text cue rather than relying on an icon's appearance. Live guidance inspected; target execution and README adoption remain unverified.
