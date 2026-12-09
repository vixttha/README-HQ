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

**Problem.** A database integrity check does not cover every logical constraint. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Document structural integrity checks separately from foreign-key or domain-specific validation.

**Example (illustrative).** A fixture passes structural inspection but has a relationship violation detected by another check.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Run the applicable checks and report their distinct results.

**Evidence.** [Primary research lead](https://www.sqlite.org/pragma.html). Proposed documentation adaptation, not an independently executed target check.
