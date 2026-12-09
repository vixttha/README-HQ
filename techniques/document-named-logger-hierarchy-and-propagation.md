<!-- catalog
{
  "title": "Document named logger hierarchy and propagation",
  "summary": "Explain logger names and propagation settings.",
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
  "use_when": "An application uses hierarchical logging."
}
-->

# Document named logger hierarchy and propagation

**Use when.** An application uses hierarchical logging.

**Problem.** Messages unexpectedly appear through ancestor handlers.

**Practice.** Explain logger names and propagation settings.

**Example (illustrative).** A module logger forwards records to a shared root handler.

**Limits.** Use the project's real logging configuration and handler topology. Effective output depends on logger levels, handler levels, propagation and existing loggers; avoid exposing secrets in sample logs. The example is illustrative, not an executed result.

**Result to check.** Emit a test event and inspect delivery count.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/logging.config.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
