<!-- catalog
{
  "title": "Known limitations and workarounds",
  "summary": "State a known constraint and the currently supported path around it.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "troubleshooting"
  ],
  "aliases": [
    "caveats and workarounds"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A known constraint blocks a reasonable workflow and a supported workaround exists."
}
-->

# Known limitations and workarounds

**Use when.** A known constraint blocks a reasonable workflow and a supported workaround exists.

**Reader task.** First result and recovery.

**Problem.** A reader may assume a blocked task is a defect in their setup when it is a known product constraint.

**Practice.** State a known constraint and the currently supported path around it.

**Example (illustrative).** The parser skips spreadsheet formulas. Export values as CSV before importing formula-generated columns.

**Limits.** State the affected versions and supported workaround; distinguish mitigation from resolution and avoid unsafe bypasses.

**Result to check.** The listed limitation reproduces and the workaround achieves the stated scope.

**Evidence.** Illustrative practice. Add a project example or test result when this technique is evaluated.
