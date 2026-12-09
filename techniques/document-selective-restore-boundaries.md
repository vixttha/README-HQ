<!-- catalog
{
  "title": "Document selective restore boundaries",
  "summary": "Explain which objects are selected and identify required dependencies that may not be included.",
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
  "use_when": "A restore can target particular objects instead of an entire database."
}
-->

# Document selective restore boundaries

**Use when.** A restore can target particular objects instead of an entire database.

**Problem.** A selective restore can omit dependencies or restore objects in a way that does not recreate the intended application.

**Practice.** Explain which objects are selected and identify required dependencies that may not be included.

**Example (illustrative).** A table-only fixture restore identifies its required schema dependencies.

**Limits.** Check source and restore tool versions, backup type and required roles. Exercise restoration in a separate disposable destination; never infer that a live database is safe to overwrite. The illustrative example is not an executed result.

**Result to check.** Restore the selected objects into a disposable destination and inspect completeness.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
