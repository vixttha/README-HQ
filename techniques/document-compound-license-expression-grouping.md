<!-- catalog
{
  "title": "Document compound license expression grouping",
  "summary": "Display the complete expression with intentional parentheses and link its authoritative metadata.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "spdx-expressions",
    "research-expansion",
    "expansion-v016"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Several licenses and operators appear in one expression."
}
-->

# Document compound license expression grouping

**Use when.** Several licenses and operators appear in one expression.

**Problem.** A simplified README rendering changes the interpretation of grouped alternatives.

**Practice.** Display the complete expression with intentional parentheses and link its authoritative metadata.

**Example (illustrative).** A grouped OR choice is kept distinct from an additional AND obligation.

**Limits.** Do not infer legal intent from formatting or silently normalize a disputed expression. The example and proposed check are not target execution evidence.

**Result to check.** Compare the exact published expression with authoritative metadata and inspect whether parentheses change the parse of a mixed AND/OR expression.

**Evidence.** [Primary research lead](https://github.com/spdx/spdx-spec/blob/develop/docs/annexes/spdx-license-expressions.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/spdx/spdx-spec/blob/bc6f1c0bb3cc5a84fc665df11819a1d3af51b42d/docs/annexes/spdx-license-expressions.md). The specification places WITH before AND before OR; parentheses can change the order. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [distinguish alternative license selection from cumulative obligations](distinguish-alternative-license-selection-from-cumulative-obligations.md). Operator precedence and grouping, rather than individual operator meaning.
