<!-- catalog
{
  "title": "Distinguish alternative license selection from cumulative obligations",
  "summary": "Explain the expression's choice or combined-obligation semantics without changing its legal terms.",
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
  "use_when": "A project declares a compound SPDX license expression."
}
-->

# Distinguish alternative license selection from cumulative obligations

**Use when.** A project declares a compound SPDX license expression.

**Problem.** Readers treat a choice between licenses as requiring all of them or vice versa.

**Practice.** Explain the expression's choice or combined-obligation semantics without changing its legal terms.

**Example (illustrative).** A dual-license expression using OR identifies an alternative choice.

**Limits.** Check the approved legal text and exact expression grammar. SPDX identifiers summarize terms; they do not grant rights, establish ownership or replace license review. The example is illustrative, not an executed result.

**Result to check.** Compare the published expression with the actual authoritative license texts.

**Evidence.** [Primary research lead](https://github.com/spdx/spdx-spec/blob/develop/docs/annexes/spdx-license-expressions.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Normative license expression grammar](https://github.com/spdx/spdx-spec/blob/bc6f1c0bb3cc5a84fc665df11819a1d3af51b42d/docs/annexes/spdx-license-expressions.md). The specification separates alternatives and combined terms; interpretation still depends on the actual licenses. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
