<!-- catalog
{
  "title": "Describe timer accuracy window",
  "summary": "State the accuracy setting and timing expectations.",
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
  "use_when": "A timer is configured for a nominal time."
}
-->

# Describe timer accuracy window

**Use when.** A timer is configured for a nominal time.

**Problem.** Readers expect exact-second execution regardless of coalescing.

**Practice.** State the accuracy setting and timing expectations.

**Example (illustrative).** A scheduled fixture permits a small activation window.

**Limits.** Use the target systemd version and exact timer configuration. Calendar time, monotonic time, accuracy and delay are distinct; use a disposable unit and inspect actual activation rather than assuming exact scheduling. The example is illustrative, not an executed result.

**Result to check.** Compare trigger observations with configured tolerance.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
