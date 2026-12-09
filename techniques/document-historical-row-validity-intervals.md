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

**Limits.** Match the adapter, snapshot strategy, unique key and incremental configuration. Use disposable warehouse fixtures; history preservation and full-rebuild equivalence depend on the actual implementation. The example is illustrative, not an executed result.

**Result to check.** Check a sample entity across two changes.

**Evidence.** [Primary research lead](https://docs.getdbt.com/best-practices/how-we-handle-cdc/2-choosing-incremental-or-snapshots). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
