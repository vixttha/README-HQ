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

**Limits.** Check source and restore tool versions, backup type and required roles. Exercise restoration in a separate disposable destination; never infer that a live database is safe to overwrite. The illustrative example is not an executed result.

**Result to check.** Inspect a synthetic single-database dump and separate global-object output; confirm the documented roles and tablespaces are represented in the appropriate artifact.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 global objects](https://www.postgresql.org/docs/18/app-pg-dumpall.html). The guide documents a globals-only option and distinguishes database-level and cluster-level information. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
