<!-- catalog
{
  "title": "Separate integrity and relationship validation",
  "summary": "Document structural integrity checks separately from foreign-key or domain-specific validation.",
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
  "use_when": "A database integrity check does not cover every logical constraint."
}
-->

# Separate integrity and relationship validation

**Use when.** A database integrity check does not cover every logical constraint.

**Problem.** An integrity check can pass while foreign-key relationships remain invalid if relationship checks are not run.

**Practice.** Document structural integrity checks separately from foreign-key or domain-specific validation.

**Example (illustrative).** A fixture passes structural inspection but has a relationship violation detected by another check.

**Limits.** Use a deliberately prepared fixture, never disable constraints or insert invalid data in production. A clean structural and relationship report is still not a complete business-rule or durability check. The example is illustrative, not an executed result.

**Result to check.** In a disposable fixture constructed with a known orphan relationship, run `PRAGMA main.integrity_check` and `PRAGMA main.foreign_key_check`. Confirm the structural result and relationship violation independently; test domain invariants with their own queries.

**Evidence.** [SQLite integrity_check and foreign_key_check](https://www.sqlite.org/pragma.html#pragma_integrity_check) — Structural checks do not detect foreign-key violations; [the dedicated relationship check](https://www.sqlite.org/pragma.html#pragma_foreign_key_check) reports those separately. Live reference reviewed; target execution and README adoption remain unverified.

**Source reconciliation (2026-12-08).** [PRAGMA integrity_check and foreign_key_check](https://www.sqlite.org/pragma.html#pragma_integrity_check). Structural integrity checking does not report foreign-key violations; use the separate relationship check. Live reference. This establishes source context only; the target check has not been executed.
