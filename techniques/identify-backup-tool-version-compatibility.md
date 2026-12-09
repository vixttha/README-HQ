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

**Problem.** A database dump utility may have version-specific compatibility. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Name the actual source, tool and target versions and link their supported compatibility policy.

**Example (illustrative).** A migration record identifies all three database/tool versions.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Test the named version route with a disposable fixture.

**Evidence.** [Primary research lead](https://www.postgresql.org/docs/current/backup.html). Proposed documentation adaptation, not an independently executed target check.
