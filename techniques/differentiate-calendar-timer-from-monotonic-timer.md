<!-- catalog
{
  "title": "Differentiate calendar timer from monotonic timer",
  "summary": "State which timer mechanism governs the schedule.",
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
  "use_when": "A scheduled service uses systemd activation."
}
-->

# Differentiate calendar timer from monotonic timer

**Use when.** A scheduled service uses systemd activation.

**Problem.** Readers confuse clock schedules with elapsed-time triggers.

**Practice.** State which timer mechanism governs the schedule.

**Example (illustrative).** A calendar task runs daily while another uses elapsed startup time.

**Limits.** Use the target systemd version and exact timer configuration. Calendar time, monotonic time, accuracy and delay are distinct; use a disposable unit and inspect actual activation rather than assuming exact scheduling. The example is illustrative, not an executed result.

**Result to check.** Inspect next-trigger information for both.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
