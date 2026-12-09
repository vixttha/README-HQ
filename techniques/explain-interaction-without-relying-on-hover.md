<!-- catalog
{
  "title": "Explain interaction without relying on hover",
  "summary": "Provide a direct text or link route to required information and avoid making hover the only access path.",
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
  "use_when": "A README points to information shown by a hover interaction."
}
-->

# Explain interaction without relying on hover

**Use when.** A README points to information shown by a hover interaction.

**Problem.** A required tooltip or action may remain unavailable to readers without pointer hover.

**Practice.** Provide a direct text or link route to required information and avoid making hover the only access path.

**Example (illustrative).** A tooltip's prerequisite is also written in the setup guide.

**Limits.** The cited criterion has scope and exceptions; a direct text alternative alone does not establish compliance for all interactive content. The example is illustrative, not an executed result.

**Result to check.** In the actual rendered fixture, reach the information using a keyboard or a documented direct route. Where custom hover/focus content applies, inspect its dismissal, persistence and pointer access separately.

**Evidence.** [WCAG 2.2 dated recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/#content-on-hover-or-focus). Additional hover/focus content has specific persistence, dismissal and hoverability requirements; essential information needs an operable route. Fixed dated recommendation inspected; target execution and README adoption remain unverified.
