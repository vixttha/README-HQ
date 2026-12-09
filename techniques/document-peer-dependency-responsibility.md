<!-- catalog
{
  "title": "Document peer dependency responsibility",
  "summary": "Name the host package and supported range separately from the plugin installation.",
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
  "use_when": "A plugin relies on a host package supplied by the consuming project."
}
-->

# Document peer dependency responsibility

**Use when.** A plugin relies on a host package supplied by the consuming project.

**Problem.** Readers install the plugin without a compatible host.

**Practice.** Name the host package and supported range separately from the plugin installation.

**Example (illustrative).** A chart plugin expects the host chart library in the application.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Install the plugin with a supported host and run the integration example.

**Evidence.** [Primary research lead](https://docs.npmjs.com/cli/configuring-npm/package-json/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
