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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Import each documented specifier from a packed installation.

**Evidence.** [Primary research lead](https://github.com/nodejs/node/blob/main/doc/api/packages.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
