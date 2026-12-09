<!-- catalog
{
  "title": "Document module type interpretation boundary",
  "summary": "Identify the package type and exceptions for .mjs and .cjs files.",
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
  "use_when": "A package contains JavaScript files under a package type declaration."
}
-->

# Document module type interpretation boundary

**Use when.** A package contains JavaScript files under a package type declaration.

**Problem.** Readers cannot tell how .js files are interpreted.

**Practice.** Identify the package type and exceptions for .mjs and .cjs files.

**Example (illustrative).** The tools directory uses .cjs even though the root type is module.

**Limits.** Use the supported Node release and actual package export/import configuration. Internal aliases and entry-point conditions differ from public import guarantees; test a packed consumer install. The example is illustrative, not an executed result.

**Result to check.** Run the documented script with the declared Node version.

**Evidence.** [Primary research lead](https://github.com/nodejs/node/blob/main/doc/api/packages.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
