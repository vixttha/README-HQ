<!-- catalog
{
  "title": "Document service stop timeout escalation boundary",
  "summary": "Describe configured stop deadline and application shutdown obligations.",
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
  "use_when": "A service may need time for graceful shutdown."
}
-->

# Document service stop timeout escalation boundary

**Use when.** A service may need time for graceful shutdown.

**Problem.** Readers assume the manager waits indefinitely.

**Practice.** Describe configured stop deadline and application shutdown obligations.

**Example (illustrative).** A test worker flushes pending output before the deadline.

**Limits.** Use the actual unit type and manager configuration in a disposable environment. Active status, process state, application readiness and successful exit are distinct; avoid stopping production units for examples. The example is illustrative, not an executed result.

**Result to check.** Observe a controlled shutdown in a disposable environment.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
