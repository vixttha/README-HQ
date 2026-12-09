<!-- catalog
{
  "title": "Avoid a visual-only legend",
  "summary": "State the meaning of the markers in adjacent text and refer to entities by name.",
  "tasks": [
    "verification",
    "demo"
  ],
  "tags": [
    "accessibility",
    "research-expansion",
    "a11y"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A chart or architecture image uses markers or line styles."
}
-->

# Avoid a visual-only legend

**Use when.** A chart or architecture image uses markers or line styles.

**Problem.** A legend that only associates colors or shapes with outcomes becomes ambiguous without the visual encoding.

**Practice.** State the meaning of the markers in adjacent text and refer to entities by name.

**Example (illustrative).** Dashed connections mean optional integration; solid connections mean runtime calls.

**Limits.** Do not imply that textual cues automatically satisfy contrast, keyboard or screen-reader requirements. The example is illustrative, not an executed result.

**Result to check.** Inspect a representative rendered legend without color and without the graphic. Verify the adjacent labels or table identify each series and state without referring to its appearance alone.

**Evidence.** [WCAG 2.2 dated recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/#use-of-color). Color alone must not carry essential distinctions; the reader needs another usable cue. Fixed dated recommendation inspected; target execution and README adoption remain unverified.
