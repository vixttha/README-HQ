<!-- catalog
{
  "title": "Document dual package state separation",
  "summary": "State whether mixed loading shares state and show the supported integration pattern.",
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
  "use_when": "A package ships independent ESM and CommonJS entry implementations."
}
-->

# Document dual package state separation

**Use when.** A package ships independent ESM and CommonJS entry implementations.

**Problem.** Using both entry points may yield separate singleton state.

**Practice.** State whether mixed loading shares state and show the supported integration pattern.

**Example (illustrative).** Use one module format consistently if the implementations maintain separate caches.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Load both entry points in one process and compare documented state behavior.

**Evidence.** [Primary research lead](https://github.com/nodejs/node/blob/main/doc/api/packages.md). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
