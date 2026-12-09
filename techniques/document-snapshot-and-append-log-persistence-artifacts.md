<!-- catalog
{
  "title": "Document snapshot and append-log persistence artifacts",
  "summary": "Identify the enabled mechanism and its artifact locations using the actual deployment configuration.",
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
  "use_when": "A Redis deployment supports multiple persistence mechanisms."
}
-->

# Document snapshot and append-log persistence artifacts

**Use when.** A Redis deployment supports multiple persistence mechanisms.

**Problem.** Operators preserve the wrong files when reconstructing state.

**Practice.** Identify the enabled mechanism and its artifact locations using the actual deployment configuration.

**Example (illustrative).** One fixture uses snapshot files; another uses the append-only persistence directory.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Inspect the generated persistence artifacts after a controlled write.

**Evidence.** [Primary research lead](https://redis.io/docs/latest/management/persistence/). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
