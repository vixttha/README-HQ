<!-- catalog
{
  "title": "Document backup restoration role requirements",
  "summary": "State the actual required role and explain whether ownership restoration is applicable.",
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
  "use_when": "A restore creates objects with ownership or privilege requirements."
}
-->

# Document backup restoration role requirements

**Use when.** A restore creates objects with ownership or privilege requirements.

**Problem.** A restore can fail or produce incorrect ownership when the required database roles are absent.

**Practice.** State the actual required role and explain whether ownership restoration is applicable.

**Example (illustrative).** A cluster-level restore needs authorized privileges not required by a read-only inspection.

**Limits.** Do not use elevated credentials by default. Changing ownership or suppressing ACL restoration changes security semantics; record the choice and test it separately. Never publish role credentials or dump secrets. The example is illustrative, not an executed result.

**Result to check.** In an isolated trusted fixture, create the required roles and restore with the documented ownership policy. Query `pg_roles` for required roles and inspect `pg_class.relowner` and grants for restored objects. Test an authorized `--no-owner` restore separately if supported, and confirm the expected changed owner.

**Evidence.** [PostgreSQL 18 documentation — Options: --no-owner, --no-acl and --role](https://www.postgresql.org/docs/18/app-pgrestore.html). Restoring original ownership differs from assigning ownership to the restore role; privilege restoration is controlled separately. Edition-specific documentation, not a commit pin; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 SQL dump and restore](https://www.postgresql.org/docs/18/backup-dump.html). Dump and restore permissions differ; verify role ownership and grants rather than defaulting to elevated access. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
