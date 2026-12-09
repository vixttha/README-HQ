<!-- catalog
{
  "title": "Explain service restart policy versus manual stop",
  "summary": "State which exit conditions invoke restart and distinguish administrative stop.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "systemd-service",
    "research-expansion",
    "expansion-v0110"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A unit is configured to restart after failures."
}
-->

# Explain service restart policy versus manual stop

**Use when.** A unit is configured to restart after failures.

**Problem.** Readers assume every stop triggers the same recovery.

**Practice.** State which exit conditions invoke restart and distinguish administrative stop.

**Example (illustrative).** A test service restarts after a controlled failure.

**Limits.** Use the actual unit type and manager configuration in a disposable environment. Active status, process state, application readiness and successful exit are distinct; avoid stopping production units for examples. The example is illustrative, not an executed result.

**Result to check.** Compare controlled failure with an intentional stop.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
