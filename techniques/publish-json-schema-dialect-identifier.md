<!-- catalog
{
  "title": "Publish JSON Schema dialect identifier",
  "summary": "State the dialect and compatible validator configuration.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "schema-dialect",
    "research-expansion",
    "expansion-v018"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A schema depends on particular keyword semantics."
}
-->

# Publish JSON Schema dialect identifier

**Use when.** A schema depends on particular keyword semantics.

**Problem.** Readers validate it with an incompatible dialect.

**Practice.** State the dialect and compatible validator configuration.

**Example (illustrative).** The schema declares draft 2020-12.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Validate a representative fixture with the chosen dialect.

**Evidence.** [Primary research lead](https://json-schema.org/understanding-json-schema/reference/schema). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
