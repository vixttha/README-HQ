<!-- catalog
{
  "title": "Publish service exit status success mapping",
  "summary": "Document configured success statuses and application meanings.",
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
  "use_when": "A service recognizes selected exit statuses as successful."
}
-->

# Publish service exit status success mapping

**Use when.** A service recognizes selected exit statuses as successful.

**Problem.** Operators misread nonzero exit outcomes.

**Practice.** Document configured success statuses and application meanings.

**Example (illustrative).** A designated fixture exit code is treated as successful.

**Limits.** Use the actual unit type and manager configuration in a disposable environment. Active status, process state, application readiness and successful exit are distinct; avoid stopping production units for examples. The example is illustrative, not an executed result.

**Result to check.** Inspect the unit result for that fixture.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
