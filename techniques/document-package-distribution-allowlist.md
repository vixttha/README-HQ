<!-- catalog
{
  "title": "Document package distribution allowlist",
  "summary": "Describe which generated files and assets are included; link the manifest rule.",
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
  "use_when": "Published npm files are selected explicitly."
}
-->

# Document package distribution allowlist

**Use when.** Published npm files are selected explicitly.

**Problem.** Readers expect repository-only files to ship in the registry archive.

**Practice.** Describe which generated files and assets are included; link the manifest rule.

**Example (illustrative).** The archive includes dist and schemas but excludes test fixtures.

**Limits.** Inspect the actual packed archive, package metadata and clean consumer install. Repository files, public registry visibility, dependency relationships and lifecycle execution are separate facts. The example is illustrative, not an executed result.

**Result to check.** Inspect the output of npm pack --dry-run.

**Evidence.** [Primary research lead](https://docs.npmjs.com/cli/configuring-npm/package-json/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
