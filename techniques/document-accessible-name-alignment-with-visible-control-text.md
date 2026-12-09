<!-- catalog
{
  "title": "Document accessible name alignment with visible control text",
  "summary": "State the expected accessible name and compare it with visible text.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "wcag-interaction",
    "research-expansion",
    "expansion-v018",
    "accessibility",
    "a11y"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A control has visible and programmatic labels."
}
-->

# Document accessible name alignment with visible control text

**Use when.** A control has visible and programmatic labels.

**Problem.** Voice users cannot activate controls when names diverge.

**Practice.** State the expected accessible name and compare it with visible text.

**Example (illustrative).** A Save control exposes an accessible name containing Save.

**Limits.** Check the applicable WCAG criterion and the supported interaction modes with real keyboard or assistive-technology tests. An isolated example does not establish full accessibility conformance. The example is illustrative, not an executed result.

**Result to check.** Inspect the accessibility tree and voice interaction.

**Evidence.** [Primary research lead](https://www.w3.org/TR/WCAG22/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [2.5.3](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#label-in-name). The accessible name must contain the visible label text where applicable. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
