<!-- catalog
{
  "title": "Replace position-only navigation instructions",
  "summary": "Name a recognizable control or semantic region instead of using location alone.",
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
  "use_when": "An instruction depends on screen position."
}
-->

# Replace position-only navigation instructions

**Use when.** An instruction depends on screen position.

**Problem.** Responsive layouts, translations and different input methods can make a position-only direction misleading.

**Practice.** Name a recognizable control or semantic region instead of using location alone.

**Example (illustrative).** Choose the Export button in the report panel rather than click on the right.

**Limits.** Use visual context only as a supplement. A label must match the actual product and must not imply that all layouts are supported. The example is illustrative, not an executed result.

**Result to check.** Render a representative fixture at two widths or with a supported alternate layout; locate the same named control from the instructions without using its coordinates and verify its harmless action.

**Evidence.** [WCAG 2.2 dated recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/#sensory-characteristics). Instructions should not depend solely on sensory characteristics such as position or shape. Fixed dated recommendation inspected; target execution and README adoption remain unverified.
