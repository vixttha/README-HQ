<!-- catalog
{
  "title": "Document randomized timer delay",
  "summary": "Explain the configured randomized delay range.",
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
  "use_when": "A fleet distributes scheduled work over time."
}
-->

# Document randomized timer delay

**Use when.** A fleet distributes scheduled work over time.

**Problem.** Readers misinterpret intentionally delayed starts as malfunction.

**Practice.** Explain the configured randomized delay range.

**Example (illustrative).** A test timer spreads starts within a bounded interval.

**Limits.** Use the target systemd version and exact timer configuration. Calendar time, monotonic time, accuracy and delay are distinct; use a disposable unit and inspect actual activation rather than assuming exact scheduling. The example is illustrative, not an executed result.

**Result to check.** Inspect configured delay and sample activation times.

**Evidence.** [Primary research lead](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
