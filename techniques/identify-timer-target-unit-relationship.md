<!-- catalog
{
  "title": "Identify timer target unit relationship",
  "summary": "Show the timer-to-service mapping and distinguish their roles.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "systemd-timer",
    "research-expansion",
    "expansion-v0110"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A timer activates a separate service."
}
-->

# Identify timer target unit relationship

**Use when.** A timer activates a separate service.

**Problem.** Readers enable the service rather than the scheduling unit.

**Practice.** Show the timer-to-service mapping and distinguish their roles.

**Example (illustrative).** A report timer activates report.service.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect both unit definitions and the next trigger.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
