<!-- catalog
{
  "title": "Explain persistent timer missed activation behavior",
  "summary": "Document persistence setting and supported catch-up behavior.",
  "tasks": [
    "handoff",
    "verification",
    "quickstart"
  ],
  "tags": [
    "systemd-timer",
    "research-expansion",
    "expansion-v0110"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A calendar timer may be inactive during a scheduled time."
}
-->

# Explain persistent timer missed activation behavior

**Use when.** A calendar timer may be inactive during a scheduled time.

**Problem.** Operators cannot predict whether missed work runs later.

**Practice.** Document persistence setting and supported catch-up behavior.

**Example (illustrative).** A persistent daily timer triggers after the machine returns.

**Limits.** Use the target systemd version and exact timer configuration. Calendar time, monotonic time, accuracy and delay are distinct; use a disposable unit and inspect actual activation rather than assuming exact scheduling. The example is illustrative, not an executed result.

**Result to check.** Test a disposable missed activation.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
