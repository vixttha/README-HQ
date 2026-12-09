<!-- catalog
{
  "title": "Explain private package import mappings",
  "summary": "Show the internal alias and its scope separately from the external package API.",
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
  "use_when": "A package defines internal import aliases."
}
-->

# Explain private package import mappings

**Use when.** A package defines internal import aliases.

**Problem.** Contributors mistake internal aliases for consumer imports.

**Practice.** Show the internal alias and its scope separately from the external package API.

**Example (illustrative).** Inside the package, #config resolves to the local configuration module.

**Limits.** Use the supported Node release and actual package export/import configuration. Internal aliases and entry-point conditions differ from public import guarantees; test a packed consumer install. The example is illustrative, not an executed result.

**Result to check.** Resolve the alias inside the package and confirm the external example does not depend on it.

**Evidence.** [Primary research lead](https://github.com/nodejs/node/blob/main/doc/api/packages.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Subpath imports](https://github.com/nodejs/node/blob/30718d411d52f37b9638be3ea29b9230b22f5dc4/doc/api/packages.md). The reference describes internal import mappings; these are not ordinary public export names. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
