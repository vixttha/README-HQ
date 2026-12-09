<!-- catalog
{
  "title": "Explain database schema inspection route",
  "summary": "Link the schema source and supported metadata inspection rather than relying on an outdated diagram.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "sqlite",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "Readers need to understand the actual stored schema."
}
-->

# Explain database schema inspection route

**Use when.** Readers need to understand the actual stored schema.

**Problem.** Reading an application version alone cannot establish which tables, indexes or schema revision exist in an actual database.

**Practice.** Link the schema source and supported metadata inspection rather than relying on an outdated diagram.

**Example (illustrative).** A fixture exposes column names, types and key declarations through schema inspection.

**Limits.** Do not edit the schema table directly. Compare the selected database and application migration version rather than assuming engine version identifies the schema. The example is illustrative, not an executed result.

**Result to check.** On a disposable read-only fixture, query `SELECT type, name, sql FROM sqlite_schema ORDER BY type, name` and inspect `PRAGMA table_xinfo('example')` for a documented table. Compare names, keys and required fields against the project's actual migration definitions.

**Evidence.** [SQLite schema table](https://sqlite.org/schematab.html) — The schema catalog identifies stored tables, indexes, triggers and views. [Column metadata](https://www.sqlite.org/pragma.html#pragma_table_xinfo) provides a separate view that includes generated and hidden columns. Live reference reviewed; target execution and README adoption remain unverified.
