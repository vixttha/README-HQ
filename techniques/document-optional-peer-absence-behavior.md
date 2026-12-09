<!-- catalog
{
  "title": "Document optional peer absence behavior",
  "summary": "Identify which operations work without the peer and which need it.",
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
  "use_when": "A package has an optional host integration."
}
-->

# Document optional peer absence behavior

**Use when.** A package has an optional host integration.

**Problem.** Readers assume absence of the peer prevents all use.

**Practice.** Identify which operations work without the peer and which need it.

**Example (illustrative).** Core parsing works without the optional renderer.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Run the base operation without the optional peer and the integration with it.

**Evidence.** [Primary research lead](https://docs.npmjs.com/cli/configuring-npm/package-json/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
