<!-- catalog
{
  "title": "Document simultaneous session policy",
  "summary": "State the actual supported behavior when a new session is established and provide the applicable management route.",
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
  "use_when": "A service permits or restricts concurrent signed-in sessions."
}
-->

# Document simultaneous session policy

**Use when.** A service permits or restricts concurrent signed-in sessions.

**Problem.** A service permits or restricts concurrent signed-in sessions. The reader needs to distinguish the applicable state, artifact or action before proceeding.

**Practice.** State the actual supported behavior when a new session is established and provide the applicable management route.

**Example (illustrative).** A second disposable browser session either coexists or replaces the first as documented.

**Limits.** Consult the actual target's supported configuration, version and authority. The example does not establish actual target behavior.

**Result to check.** Sign in through two isolated test contexts and inspect outcomes.

**Evidence.** [Primary research lead](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html). Proposed documentation adaptation, not an independently executed target check.
