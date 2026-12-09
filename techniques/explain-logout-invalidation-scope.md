<!-- catalog
{
  "title": "Explain logout invalidation scope",
  "summary": "Describe which session or tokens are invalidated and which other sessions remain active.",
  "tasks": [
    "handoff",
    "verification"
  ],
  "tags": [
    "session-security",
    "research-expansion"
  ],
  "aliases": [],
  "evidence": "unverified",
  "status": "active",
  "use_when": "A user can sign out of one or multiple sessions."
}
-->

# Explain logout invalidation scope

**Use when.** A user can sign out of one or multiple sessions.

**Problem.** A user can sign out of one or multiple sessions. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** Describe which session or tokens are invalidated and which other sessions remain active.

**Example (illustrative).** Signing out a test browser terminates that session but does not promise termination of every device.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Observe the original and separate test sessions after logout.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
