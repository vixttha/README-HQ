<!-- catalog
{
  "title": "Explain incremental logging configuration scope",
  "summary": "Document the settings that can change in that mode.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "python-logging",
    "research-expansion",
    "expansion-v0110",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A runtime updates logging without replacing all objects."
}
-->

# Explain incremental logging configuration scope

**Use when.** A runtime updates logging without replacing all objects.

**Problem.** Readers assume every formatter and handler can be redefined incrementally.

**Practice.** Document the settings that can change in that mode.

**Example (illustrative).** An operator adjusts a handler threshold.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect actual level and handler identity after the update.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/logging.config.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
