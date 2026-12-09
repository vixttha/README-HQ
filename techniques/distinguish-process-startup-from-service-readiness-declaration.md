<!-- catalog
{
  "title": "Distinguish process startup from service readiness declaration",
  "summary": "Document the service type and intended readiness signal.",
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
  "use_when": "A systemd service has a configurable startup type."
}
-->

# Distinguish process startup from service readiness declaration

**Use when.** A systemd service has a configurable startup type.

**Problem.** Readers treat process creation as readiness.

**Practice.** Document the service type and intended readiness signal.

**Example (illustrative).** A notify-type fixture reports readiness after initialization.

**Limits.** Use the actual unit type and manager configuration in a disposable environment. Active status, process state, application readiness and successful exit are distinct; avoid stopping production units for examples. The example is illustrative, not an executed result.

**Result to check.** Observe the service state and application readiness.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.

**Related technique.** [Give a readiness check before the first request](give-a-readiness-check-before-the-first-request.md). This specialization documents systemd unit readiness; the generic technique documents an observable dependency readiness check.
