<!-- catalog
{
  "title": "Keep executable examples as selectable text",
  "summary": "Provide the actual command or code as text, using an image only to illustrate appearance or behavior.",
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
  "use_when": "An image depicts a terminal or source snippet."
}
-->

# Keep executable examples as selectable text

**Use when.** An image depicts a terminal or source snippet.

**Problem.** A screenshot of a command cannot reliably be copied, searched or interpreted by assistive input.

**Practice.** Provide the actual command or code as text, using an image only to illustrate appearance or behavior.

**Example (illustrative).** A terminal screenshot is accompanied by its copyable command.

**Limits.** Copyability does not establish safety or portability. Identify placeholders, shell syntax and required context before execution. The example is illustrative, not an executed result.

**Result to check.** From the actual rendered README, select and copy the synthetic command into a disposable fixture; compare the copied text with the source and verify the intended harmless result.

**Evidence.** [Google developer documentation style guide](https://developers.google.com/style/accessibility). Text-based instructions and accessible alternatives avoid hiding important information in visual-only content. Live guidance inspected; target execution and README adoption remain unverified.
