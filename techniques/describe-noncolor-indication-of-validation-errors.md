<!-- catalog
{
  "title": "Describe noncolor indication of validation errors",
  "summary": "Show accompanying text or another meaningful indicator.",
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
  "use_when": "A form highlights invalid fields by color."
}
-->

# Describe noncolor indication of validation errors

**Use when.** A form highlights invalid fields by color.

**Problem.** Users cannot locate errors from color alone.

**Practice.** Show accompanying text or another meaningful indicator.

**Example (illustrative).** An invalid date displays a textual explanation.

**Limits.** Check the applicable WCAG criterion and the supported interaction modes with real keyboard or assistive-technology tests. An isolated example does not establish full accessibility conformance. The example is illustrative, not an executed result.

**Result to check.** Verify the error can be understood without color.

**Evidence.** [Primary research lead](https://www.w3.org/TR/WCAG22/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [1.4.1 and 3.3.1](https://www.w3.org/TR/2024/REC-WCAG22-20241212/#use-of-color). Color cannot be the only visual cue, and identified input errors require descriptive text. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.

**Related technique.** [Give color-coded information a text label](give-color-coded-information-a-text-label.md). The linked general practice handles color-dependent meaning. This specialization adds error identification and corrective feedback; do not duplicate the same visual legend.
