<!-- catalog
{
  "title": "Distinguish logger level from handler threshold",
  "summary": "Describe both filtering boundaries.",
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
  "use_when": "Logging has independent filtering levels."
}
-->

# Distinguish logger level from handler threshold

**Use when.** Logging has independent filtering levels.

**Problem.** Readers expect setting a logger level to guarantee every output.

**Practice.** Describe both filtering boundaries.

**Example (illustrative).** A debug-enabled logger feeds an info-only handler.

**Limits.** Use the project's real logging configuration and handler topology. Effective output depends on logger levels, handler levels, propagation and existing loggers; avoid exposing secrets in sample logs. The example is illustrative, not an executed result.

**Result to check.** Emit two levels and inspect output.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/logging.config.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
