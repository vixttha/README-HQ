<!-- catalog
{
  "title": "Give a deprecation notice a replacement and timeline",
  "summary": "Name the affected interface, link the replacement or migration route, and distinguish the deprecation date from any planned retirement date.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "lifecycle"
  ],
  "aliases": [
    "retirement schedule"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A public command, API, or package is being retired in favor of another."
}
-->

# Give a deprecation notice a replacement and timeline

**Use when.** A public command, API, or package is being retired in favor of another.

**Reader task.** Handoff and maintenance.

**Problem.** Users may continue relying on an interface scheduled for removal when they cannot identify the replacement or timing.

**Practice.** Name the affected interface, link the replacement or migration route, and distinguish the deprecation date from any planned retirement date. Link the authoritative policy when it governs multiple interfaces.

**Example (illustrative).** Name the deprecation date, supported replacement, and migration guide.

**Limits.** Separate announced dates from actual removal and distinguish supported migration from a proposed alternative. Do not invent a replacement or deadline.

**Result to check.** A reader can tell when to move and which supported path to take.

**Evidence.** Research reference. Run the reader check on the target project before relying on the documented outcome.

**Research references.** [IETF Deprecation header field](https://www.rfc-editor.org/rfc/rfc9745.html) · [IETF Sunset header field](https://www.rfc-editor.org/rfc/rfc8594.html)
