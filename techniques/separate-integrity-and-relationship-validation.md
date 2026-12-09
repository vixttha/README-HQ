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

**Limits.** Use a disposable copy with the actual engine and connection configuration. Do not treat opening a file or one integrity check as proof of schema, relationship or crash-durability correctness. The illustrative example is not an executed result.

**Result to check.** Run the applicable checks and report their distinct results.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
