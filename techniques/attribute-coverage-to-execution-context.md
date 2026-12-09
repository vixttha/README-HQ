<!-- catalog
{
  "title": "Attribute coverage to execution context",
  "summary": "Explain context labels and the context-specific report route.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "coverage-context",
    "research-expansion",
    "expansion-v018",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Coverage is collected across test categories."
}
-->

# Attribute coverage to execution context

**Use when.** Coverage is collected across test categories.

**Problem.** A combined percentage hides which category exercises a line.

**Practice.** Explain context labels and the context-specific report route.

**Example (illustrative).** Unit and integration runs have distinct contexts.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Filter reports by context and compare executed lines.

**Evidence.** [Primary research lead](https://coverage.readthedocs.io/en/latest/contexts.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
