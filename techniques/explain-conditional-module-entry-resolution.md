<!-- catalog
{
  "title": "Explain conditional module entry resolution",
  "summary": "Give separate ESM and CommonJS snippets and name the selected condition.",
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
  "use_when": "A package exposes different implementations to import and require."
}
-->

# Explain conditional module entry resolution

**Use when.** A package exposes different implementations to import and require.

**Problem.** An example works in one module system but not another.

**Practice.** Give separate ESM and CommonJS snippets and name the selected condition.

**Example (illustrative).** import loads the ESM entry; require loads the CJS entry.

**Limits.** Use the supported Node release and actual package export/import configuration. Internal aliases and entry-point conditions differ from public import guarantees; test a packed consumer install. The example is illustrative, not an executed result.

**Result to check.** Run both supported examples against the distributed package.

**Evidence.** [Primary research lead](https://github.com/nodejs/node/blob/main/doc/api/packages.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Source reconciliation (2026-12-08).** [Conditional exports](https://github.com/nodejs/node/blob/30718d411d52f37b9638be3ea29b9230b22f5dc4/doc/api/packages.md). The reference describes conditional entry selection; conditions and ordering need target-specific checks. Reference supports the stated mechanism only; no target execution or observed README outcome is asserted.
