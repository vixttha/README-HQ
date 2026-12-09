<!-- catalog
{
  "title": "Document startup persistence source selection",
  "summary": "Name which configured artifact is used during startup and how recovery is checked.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "redis-persistence",
    "research-expansion",
    "expansion-v015"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A deployment enables more than one persistence mechanism."
}
-->

# Document startup persistence source selection

**Use when.** A deployment enables more than one persistence mechanism.

**Problem.** Operators expect restoration from a snapshot that is not the selected startup source.

**Practice.** Name which configured artifact is used during startup and how recovery is checked.

**Example (illustrative).** The isolated dual-mode fixture documents the startup source selected by its server version.

**Limits.** Use a disposable instance with known persistence settings and controlled restart. Acknowledgement is not a universal guarantee of disk durability; backup and recovery must be checked separately. The example is illustrative, not an executed result.

**Result to check.** Restart the fixture and inspect restored data and startup diagnostics.

**Evidence.** [Primary research lead](https://redis.io/docs/latest/management/persistence/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
