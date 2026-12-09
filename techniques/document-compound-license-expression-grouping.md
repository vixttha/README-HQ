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

**Limits.** Check the approved legal text and exact expression grammar. SPDX identifiers summarize terms; they do not grant rights, establish ownership or replace license review. The example is illustrative, not an executed result.

**Result to check.** Compare the README expression character-for-character with the approved source.

**Evidence.** [Primary research lead](https://github.com/spdx/spdx-spec/blob/develop/docs/annexes/spdx-license-expressions.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Normative grammar and parentheses](https://github.com/spdx/spdx-spec/blob/bc6f1c0bb3cc5a84fc665df11819a1d3af51b42d/docs/annexes/spdx-license-expressions.md). The grammar defines compound expressions and explicit grouping; retain the complete authoritative expression. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
