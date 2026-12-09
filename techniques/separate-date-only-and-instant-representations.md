<!-- catalog
{
  "title": "Separate date-only and instant representations",
  "summary": "Explain whether a field is a calendar date or an instant with a time basis.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "internationalization",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A product handles calendar dates and timestamped events."
}
-->

# Separate date-only and instant representations

**Use when.** A product handles calendar dates and timestamped events.

**Problem.** A product handles calendar dates and timestamped events. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain whether a field is a calendar date or an instant with a time basis.

**Example (illustrative).** A due date has no time-of-day meaning while a recorded event has an explicit time basis.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect fixture parsing and rendering for both field types.

**Evidence.** [Primary research lead](https://www.w3.org/TR/international-specs/). Proposed documentation adaptation, not an independently executed target check.
