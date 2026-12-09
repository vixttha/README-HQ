<!-- catalog
{
  "title": "Explain restore destination version isolation",
  "summary": "Name the destination version and configuration separately from the source to prevent accidental production replacement.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "postgresql",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A backup is restored into a separate database environment."
}
-->

# Explain restore destination version isolation

**Use when.** A backup is restored into a separate database environment.

**Problem.** A restore into an incompatible version or the live destination can fail or overwrite unrelated state.

**Practice.** Name the destination version and configuration separately from the source to prevent accidental production replacement.

**Example (illustrative).** A rehearsal restores to a dedicated local test cluster.

**Limits.** A database name alone does not distinguish servers. Confirm the actual host or socket and credentials; avoid `--create` and `--clean` unless a separately authorized isolated procedure specifically requires them. The example is illustrative, not an executed result.

**Result to check.** Before any trusted fixture restore, query `SELECT current_database(), inet_server_addr(), inet_server_port(), current_user, version();` on the isolated destination and verify it against the planned fixture identity. Restore without `--create` or `--clean`, using `--exit-on-error`. Compare expected fixture rows and confirm source state is unchanged.

**Evidence.** [PostgreSQL 18 documentation — Description and options --dbname, --create, --exit-on-error](https://www.postgresql.org/docs/18/app-pgrestore.html). The explicit connection destination and archive database name may differ when database creation is requested; restore executes SQL from its source. Edition-specific documentation, not a commit pin; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 destination and Warning](https://www.postgresql.org/docs/18/app-pgrestore.html). The restore utility can execute source-controlled SQL. Use a trusted archive and independent destination. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.

**Related technique.** [show a restore check against a separate destination](show-a-restore-check-against-a-separate-destination.md). The general rehearsal demonstrates recoverability; this PostgreSQL specialization verifies the destination server, database, role and version before any restore command.
