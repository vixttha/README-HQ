<!-- catalog
{
  "title": "Explain repeated local time disambiguation",
  "summary": "Document how ambiguous local timestamps select an occurrence.",
  "tasks": [
    "handoff",
    "quickstart"
  ],
  "tags": [
    "python-zoneinfo",
    "research-expansion",
    "expansion-v0110",
    "python"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A local clock repeats during a time zone transition."
}
-->

# Explain repeated local time disambiguation

**Use when.** A local clock repeats during a time zone transition.

**Problem.** Readers cannot identify which occurrence is intended.

**Practice.** Document how ambiguous local timestamps select an occurrence.

**Example (illustrative).** A repeated hour has two distinct UTC instants.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Convert both fixture occurrences to UTC.

**Evidence.** [Primary research lead](https://docs.python.org/3/library/zoneinfo.html). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
