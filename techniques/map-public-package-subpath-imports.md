<!-- catalog
{
  "title": "Map public package subpath imports",
  "summary": "List supported import specifiers beside their purpose; avoid exposing internal disk paths.",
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
  "use_when": "A package exports several entry points."
}
-->

# Map public package subpath imports

**Use when.** A package exports several entry points.

**Problem.** Readers import internal files that are not supported.

**Practice.** List supported import specifiers beside their purpose; avoid exposing internal disk paths.

**Example (illustrative).** Use import from 'example/parser' rather than 'example/dist/parser.js'.

**Limits.** Use the supported Node release and actual package export/import configuration. Internal aliases and entry-point conditions differ from public import guarantees; test a packed consumer install. The example is illustrative, not an executed result.

**Result to check.** Import each documented specifier from a packed installation.

**Evidence.** [Primary research lead](https://github.com/nodejs/node/blob/main/doc/api/packages.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Subpath exports](https://github.com/nodejs/node/blob/30718d411d52f37b9638be3ea29b9230b22f5dc4/doc/api/packages.md). The reference documents public entry mappings and encapsulation. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
