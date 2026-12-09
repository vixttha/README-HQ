<!-- catalog
{
  "title": "Identify backup tool version compatibility",
  "summary": "Name the actual source, tool and target versions and link their supported compatibility policy.",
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
  "use_when": "A database dump utility may have version-specific compatibility."
}
-->

# Identify backup tool version compatibility

**Use when.** A database dump utility may have version-specific compatibility.

**Problem.** A dump or restore tool that does not support the source or target server version may reject an otherwise valid backup.

**Practice.** Name the actual source, tool and target versions and link their supported compatibility policy.

**Example (illustrative).** A migration record identifies all three database/tool versions.

**Limits.** Do not generalize logical dump compatibility to physical data directories. Check extension availability, server/client version policy and destination SQL support; a successful dump does not prove a successful cross-version restore. The example is illustrative, not an executed result.

**Result to check.** Capture `pg_dump --version`, `pg_restore --version`, and source/target `SHOW server_version` from explicitly selected disposable connections. Compare with the tool edition's compatibility notes before using a trusted fixture. Record the supported version combination and schema/data restore results, including any refusal.

**Evidence.** [PostgreSQL 18 documentation — Notes: supported server versions](https://www.postgresql.org/docs/18/app-pgdump.html). The dump client rejects a newer-major source; importing into an older-major target is not guaranteed. Edition-specific documentation, not a commit pin; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 Notes](https://www.postgresql.org/docs/18/app-pgdump.html). The guide warns that output is not guaranteed to restore into an older major server; inspect source, utility and target versions. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
