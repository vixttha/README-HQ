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

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Test a disposable missed activation.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
