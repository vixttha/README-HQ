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

**Limits.** Check the approved legal text and exact expression grammar. SPDX identifiers summarize terms; they do not grant rights, establish ownership or replace license review. The example is illustrative, not an executed result.

**Result to check.** Inspect the exact expression and corresponding exception text.

**Evidence.** [Primary research lead](https://github.com/spdx/spdx-spec/blob/develop/docs/annexes/spdx-license-expressions.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [WITH expression grammar (line 30)](https://github.com/spdx/spdx-spec/blob/bc6f1c0bb3cc5a84fc665df11819a1d3af51b42d/docs/annexes/spdx-license-expressions.md). The grammar attaches a license addition/exception to a simple expression, not arbitrary unrelated terms. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
