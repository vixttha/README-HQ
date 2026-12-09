<!-- catalog
{
  "title": "Disclose telemetry defaults and controls",
  "summary": "Name the data a tool collects, the default participation state, and how to view or change the setting.",
  "tasks": [
    "overview",
    "verification"
  ],
  "tags": [
    "project-scope"
  ],
  "aliases": [
    "telemetry opt out"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Installation or normal use can collect or transmit usage data."
}
-->

# Disclose telemetry defaults and controls

**Use when.** Installation or normal use can collect or transmit usage data.

**Reader task.** Purpose and audience.

**Problem.** A reader may unknowingly transmit usage data when the default collection state and available controls are not described.

**Practice.** Name the data a tool collects, the default participation state, and how to view or change the setting. Next.js documents the data collected and its opt-out control.

**Example (illustrative).** Crash reports are disabled by default. Enable them in Settings and review which fields are sent.

**Limits.** Describe actual data, destinations and controls at the relevant version; distinguish optional analytics from required operational traffic. Do not claim anonymity or deletion guarantees without evidence.

**Result to check.** A clean install matches the stated default and the documented control changes it.

**Evidence.** Research reference. Run the reader check on the target project before relying on the documented outcome.

**Research references.** [Next.js telemetry documentation](https://nextjs.org/telemetry)
