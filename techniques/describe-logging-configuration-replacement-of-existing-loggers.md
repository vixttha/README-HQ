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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Emit before and after configuration.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/logging.config.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
