<!-- catalog
{
  "title": "Explain a focus transition after an action",
  "summary": "Describe the new active area and how to resume the task when focus movement matters.",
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
  "use_when": "A UI action moves focus to a different dialog or region."
}
-->

# Explain a focus transition after an action

**Use when.** A UI action moves focus to a different dialog or region.

**Problem.** After a dialog opens or closes, a reader may lose the location of the next actionable control.

**Practice.** Describe the new active area and how to resume the task when focus movement matters.

**Example (illustrative).** After opening the dialog, use its filename field and confirm the action.

**Limits.** Do not infer focus management from a screenshot. Actual expected focus behavior depends on the interaction pattern; do not force a universal transition. The example is illustrative, not an executed result.

**Result to check.** Activate a synthetic dialog with the supported keyboard route; inspect the new focus target and subsequent sequence, then close it and check the documented resumption point.

**Evidence.** [WCAG 2.2 dated recommendation](https://www.w3.org/TR/2023/REC-WCAG22-20231005/#focus-order). Sequential focus must preserve meaning and operability when sequence matters. Fixed dated recommendation inspected; target execution and README adoption remain unverified.
