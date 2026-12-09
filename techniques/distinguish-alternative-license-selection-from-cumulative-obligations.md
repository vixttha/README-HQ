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

**Limits.** Syntax cannot establish compatibility, ownership or which terms apply to particular files. The example and proposed check are not target execution evidence.

**Result to check.** Compare the approved expression and authoritative license texts; explicitly label each branch of an OR choice and each AND obligation.

**Evidence.** [Primary research lead](https://github.com/spdx/spdx-spec/blob/develop/docs/annexes/spdx-license-expressions.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/spdx/spdx-spec/blob/bc6f1c0bb3cc5a84fc665df11819a1d3af51b42d/docs/annexes/spdx-license-expressions.md). OR denotes a choice, whereas AND requires simultaneous compliance with the applicable terms. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document compound license expression grouping](document-compound-license-expression-grouping.md). Meaning of each operator, not precedence in a mixed expression.
