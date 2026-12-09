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

**Limits.** Matching LicenseRef names in different documents need not mean identical terms; the reference is not itself a grant. The example and proposed check are not target execution evidence.

**Result to check.** Locate the referenced license text in the correct SPDX document, confirm the identifier and map the text to the relevant assets.

**Evidence.** [Primary research lead](https://github.com/spdx/spdx-spec/blob/develop/docs/annexes/spdx-license-expressions.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-09).** [Inspected pinned source](https://github.com/spdx/spdx-spec/blob/bc6f1c0bb3cc5a84fc665df11819a1d3af51b42d/docs/annexes/spdx-license-expressions.md). LicenseRef identifiers can be local or qualified by DocumentRef; their actual terms must be resolved in context. This supports the documented mechanism, not a target execution or reader outcome.

**Related technique.** [document license exception binding to specific license](document-license-exception-binding-to-specific-license.md). Resolving a custom license identifier, not attaching an exception.
