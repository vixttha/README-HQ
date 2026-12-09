<!-- catalog
{
  "title": "Differentiate current state model from historical snapshot",
  "summary": "Label current-state and history-preserving outputs.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "dbt-history",
    "research-expansion",
    "expansion-v018",
    "data",
    "research"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A warehouse maintains current and historical rows."
}
-->

# Differentiate current state model from historical snapshot

**Use when.** A warehouse maintains current and historical rows.

**Problem.** Readers query a current model expecting past values.

**Practice.** Label current-state and history-preserving outputs.

**Example (illustrative).** A customer model exposes latest rows while a snapshot tracks changes.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Update a fixture and query both outputs.

**Evidence.** [Primary research lead](https://docs.getdbt.com/best-practices/how-we-handle-cdc/2-choosing-incremental-or-snapshots). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
