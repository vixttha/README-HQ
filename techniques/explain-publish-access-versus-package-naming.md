<!-- catalog
{
  "title": "Explain publish access versus package naming",
  "summary": "State registry visibility and the intended publish access separately from the scope name.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "npm-distribution",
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
  "use_when": "A scoped npm package may be public or restricted."
}
-->

# Explain publish access versus package naming

**Use when.** A scoped npm package may be public or restricted.

**Problem.** Readers infer access from the scope alone.

**Practice.** State registry visibility and the intended publish access separately from the scope name.

**Example (illustrative).** The @example/tool package is public despite its organization scope.

**Limits.** Inspect the actual packed archive, package metadata and clean consumer install. Repository files, public registry visibility, dependency relationships and lifecycle execution are separate facts. The example is illustrative, not an executed result.

**Result to check.** Check registry access using an unauthenticated client if public distribution is intended.

**Evidence.** [Primary research lead](https://docs.npmjs.com/cli/configuring-npm/package-json/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
