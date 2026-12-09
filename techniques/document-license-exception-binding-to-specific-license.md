<!-- catalog
{
  "title": "Document license exception binding to specific license",
  "summary": "Preserve grouping and explain which license the exception qualifies.",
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
  "use_when": "An SPDX expression attaches an exception to a license."
}
-->

# Document license exception binding to specific license

**Use when.** An SPDX expression attaches an exception to a license.

**Problem.** Readers assume the exception applies to every license or component listed.

**Practice.** Preserve grouping and explain which license the exception qualifies.

**Example (illustrative).** A WITH expression identifies the exception attached to its named base license.

**Limits.** Grammar cannot establish an exception's substantive applicability to a project's distribution; do not extend it to unrelated assets. The example and proposed check are not target execution evidence.

**Result to check.** Inspect the approved WITH expression, locate the base license and addition texts, and verify which operand the exception qualifies.

**Evidence.** [Primary research lead](https://github.com/spdx/spdx-spec/blob/develop/docs/annexes/spdx-license-expressions.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/spdx/spdx-spec/blob/bc6f1c0bb3cc5a84fc665df11819a1d3af51b42d/docs/annexes/spdx-license-expressions.md). WITH attaches a listed exception or addition reference to a simple license expression, not an arbitrary compound expression. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document custom license reference resolution](document-custom-license-reference-resolution.md). Binding an exception/addition to a license, not resolving the underlying license text.
