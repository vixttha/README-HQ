<!-- catalog
{
  "title": "Describe logging configuration replacement of existing loggers",
  "summary": "State the chosen existing-logger policy.",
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
  "use_when": "An application applies a new logging configuration."
}
-->

# Describe logging configuration replacement of existing loggers

**Use when.** An application applies a new logging configuration.

**Problem.** Existing named loggers may become disabled unexpectedly.

**Practice.** State the chosen existing-logger policy.

**Example (illustrative).** A plugin logger remains enabled under the documented setting.

**Limits.** Use the project's real logging configuration and handler topology. Effective output depends on logger levels, handler levels, propagation and existing loggers; avoid exposing secrets in sample logs. The example is illustrative, not an executed result.

**Result to check.** Emit before and after configuration.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/logging.config.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
