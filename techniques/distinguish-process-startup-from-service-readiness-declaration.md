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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Observe the service state and application readiness.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
