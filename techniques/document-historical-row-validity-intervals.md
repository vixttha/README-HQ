<!-- catalog
{
  "title": "Document historical row validity intervals",
  "summary": "Explain validity columns and current-row convention.",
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
  "use_when": "A history table stores successive versions."
}
-->

# Document historical row validity intervals

**Use when.** A history table stores successive versions.

**Problem.** Consumers misinterpret active and closed rows.

**Practice.** Explain validity columns and current-row convention.

**Example (illustrative).** A null end timestamp identifies an open version in the example.

**Limits.** Apply only where the target actually exposes this behavior; confirm its supported version and configuration. The example is not an executed result.

**Result to check.** Check a sample entity across two changes.

**Evidence.** [Primary research lead](https://docs.getdbt.com/best-practices/how-we-handle-cdc/2-choosing-incremental-or-snapshots). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
