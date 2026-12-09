<!-- catalog
{
  "title": "Document database-level versus cluster-level backup scope",
  "summary": "State whether roles, tablespaces and other global objects are included or need a separate supported backup.",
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
  "use_when": "A backup may omit global cluster objects."
}
-->

# Document database-level versus cluster-level backup scope

**Use when.** A backup may omit global cluster objects.

**Problem.** A database-specific dump may omit cluster-wide roles or other databases needed to recreate the deployment.

**Practice.** State whether roles, tablespaces and other global objects are included or need a separate supported backup.

**Example (illustrative).** A per-database dump does not imply all cluster configuration is retained.

**Limits.** Global SQL can contain sensitive role details and tablespace paths. Do not publish actual production global dumps. Global exports alone do not preserve individual databases or all server configuration. The example is illustrative, not an executed result.

**Result to check.** On a disposable cluster containing a known synthetic role, create a database dump and a separate `pg_dumpall --globals-only --no-role-passwords` output. Inspect the database archive inventory and global script for their respective objects. Confirm the documented restoration order and verify global roles in an isolated cluster if the project requires them.

**Evidence.** [PostgreSQL 18 documentation — Description and --globals-only](https://www.postgresql.org/docs/18/app-pg-dumpall.html). Single-database dumps omit cluster-global objects such as roles and tablespaces; pg_dumpall has a separate global-object export route. Edition-specific documentation, not a commit pin; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 global objects](https://www.postgresql.org/docs/18/app-pg-dumpall.html). The guide documents a globals-only option and distinguishes database-level and cluster-level information. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
