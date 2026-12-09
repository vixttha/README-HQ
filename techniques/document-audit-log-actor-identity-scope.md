<!-- catalog
{
  "title": "Document audit log actor identity scope",
  "summary": "Explain how actor identity is represented and distinguish delegated or system actions when supported.",
  "tasks": [
    "verification"
  ],
  "tags": [
    "security-logging",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An audit record names an actor that may be a service or person."
}
-->

# Document audit log actor identity scope

**Use when.** An audit record names an actor that may be a service or person.

**Problem.** An audit record names an actor that may be a service or person. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain how actor identity is represented and distinguish delegated or system actions when supported.

**Example (illustrative).** An automated job records its service identity instead of attributing the action to an unrelated user.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Inspect a synthetic automated action's recorded actor.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
