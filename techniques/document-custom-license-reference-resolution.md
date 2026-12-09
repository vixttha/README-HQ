<!-- catalog
{
  "title": "Document custom license reference resolution",
  "summary": "Map the custom reference to its authoritative license text and applicable scope.",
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
  "use_when": "A project uses a custom SPDX license identifier."
}
-->

# Document custom license reference resolution

**Use when.** A project uses a custom SPDX license identifier.

**Problem.** Readers cannot find the actual legal text behind the identifier.

**Practice.** Map the custom reference to its authoritative license text and applicable scope.

**Example (illustrative).** A LicenseRef-Example maps to the repository's custom license document.

**Limits.** Check the approved legal text and exact expression grammar. SPDX identifiers summarize terms; they do not grant rights, establish ownership or replace license review. The example is illustrative, not an executed result.

**Result to check.** Follow the reference and compare it with the package metadata.

**Evidence.** [Primary research lead](https://github.com/spdx/spdx-spec/blob/develop/docs/annexes/spdx-license-expressions.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [license-ref grammar (line 20)](https://github.com/spdx/spdx-spec/blob/bc6f1c0bb3cc5a84fc665df11819a1d3af51b42d/docs/annexes/spdx-license-expressions.md). A local license reference has a document-scoped identity; link the actual applicable terms. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
