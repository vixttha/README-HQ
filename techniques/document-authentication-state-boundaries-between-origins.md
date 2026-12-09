<!-- catalog
{
  "title": "Document authentication state boundaries between origins",
  "summary": "Explain whether authentication is shared across those origins and which supported sign-in route applies.",
  "tasks": [
    "handoff"
  ],
  "tags": [
    "session-security",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A web product uses multiple origins or domains."
}
-->

# Document authentication state boundaries between origins

**Use when.** A web product uses multiple origins or domains.

**Problem.** A web product uses multiple origins or domains. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Explain whether authentication is shared across those origins and which supported sign-in route applies.

**Example (illustrative).** Two test origins have separate sessions unless an explicit integration supplies shared authentication.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Compare authenticated state in isolated origin contexts.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
