<!-- catalog
{
  "title": "Document package self-reference scope",
  "summary": "Show where self-reference is supported and which export map governs it.",
  "tasks": [
    "quickstart"
  ],
  "tags": [
    "node-packages",
    "research-expansion",
    "expansion-v014",
    "node-js",
    "javascript",
    "npm",
    "cli"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A package uses its own public name internally."
}
-->

# Document package self-reference scope

**Use when.** A package uses its own public name internally.

**Problem.** Contributors confuse relative source imports with public contract imports.

**Practice.** Show where self-reference is supported and which export map governs it.

**Example (illustrative).** A package test imports example/parser by its own package name.

**Limits.** Use the supported Node release and actual package export/import configuration. Internal aliases and entry-point conditions differ from public import guarantees; test a packed consumer install. The example is illustrative, not an executed result.

**Result to check.** Run the self-reference example from within the package.

**Evidence.** [Primary research lead](https://github.com/nodejs/node/blob/main/doc/api/packages.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Self-referencing a package using its name](https://github.com/nodejs/node/blob/30718d411d52f37b9638be3ea29b9230b22f5dc4/doc/api/packages.md). The reference describes self-reference through the package's public exports. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
