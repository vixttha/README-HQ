<!-- catalog
{
  "title": "Explain incremental rebuild equivalence expectations",
  "summary": "State supported equivalence assumptions and known exceptions.",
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
  "use_when": "An incremental transformation processes changed inputs."
}
-->

# Explain incremental rebuild equivalence expectations

**Use when.** An incremental transformation processes changed inputs.

**Problem.** Readers assume repeated runs equal a complete rebuild.

**Practice.** State supported equivalence assumptions and known exceptions.

**Example (illustrative).** Late updates are included through the documented policy.

**Limits.** Match the adapter, snapshot strategy, unique key and incremental configuration. Use disposable warehouse fixtures; history preservation and full-rebuild equivalence depend on the actual implementation. The example is illustrative, not an executed result.

**Result to check.** Compare fixture incremental output with a full rebuild.

**Evidence.** [Primary research lead](https://docs.getdbt.com/best-practices/how-we-handle-cdc/2-choosing-incremental-or-snapshots). Original documentation adaptation; source is a mutable reference and target-specific effectiveness is unverified.
