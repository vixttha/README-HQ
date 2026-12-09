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

**Limits.** Check source and restore tool versions, backup type and required roles. Exercise restoration in a separate disposable destination; never infer that a live database is safe to overwrite. The illustrative example is not an executed result.

**Result to check.** Capture source server, dump utility and isolated target version identities; restore the supported synthetic fixture and compare schema/data.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.

**Source reconciliation (2026-12-08).** [PostgreSQL 18 Notes](https://www.postgresql.org/docs/18/app-pgdump.html). The guide warns that output is not guaranteed to restore into an older major server; inspect source, utility and target versions. Edition-specific documentation; not an immutable commit. This establishes source context only; the target check has not been executed.
