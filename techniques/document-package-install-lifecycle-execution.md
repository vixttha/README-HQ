<!-- catalog
{
  "title": "Document package install lifecycle execution",
  "summary": "Name scripts that execute during installation and what the package needs from the host.",
  "tasks": [
    "handoff",
    "quickstart"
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
  "use_when": "A package defines install-time scripts."
}
-->

# Document package install lifecycle execution

**Use when.** A package defines install-time scripts.

**Problem.** Consumers may not expect local build or setup actions during installation.

**Practice.** Name scripts that execute during installation and what the package needs from the host.

**Example (illustrative).** A native add-on compiles during installation when a binary is unavailable.

**Limits.** Inspect the actual packed archive, package metadata and clean consumer install. Repository files, public registry visibility, dependency relationships and lifecycle execution are separate facts. The example is illustrative, not an executed result.

**Result to check.** Inspect installation logs in a clean test environment.

**Evidence.** [Primary research lead](https://docs.npmjs.com/cli/configuring-npm/package-json/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
